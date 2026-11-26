#!/usr/bin/env bash
set -eo pipefail
demo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
source "$demo/deps.sh"
base=${OA150_SIM_HOME:-"$HOME/.cache/oa150-demo"}
px4=${OA150_PX4_DIR:-"$base/px4"}
jobs=${OA150_BUILD_JOBS:-2}

if [[ ! -r /opt/ros/humble/setup.bash ]] || ! gz sim --versions | grep -q '^8\.'; then
    echo "Install ROS 2 Humble and Gazebo Harmonic first (see README.md)." >&2
    exit 1
fi
mkdir -p "$base/ws/src"
checkout() {
    local url=$1 rev=$2 dir=$3
    if [[ ! -e "$dir/.git" ]]; then
        git init -q "$dir"
        git -C "$dir" remote add origin "$url"
    fi
    if ! git -C "$dir" cat-file -e "$rev^{commit}" 2>/dev/null; then
        git -C "$dir" fetch --depth 1 origin "$rev"
    fi
    if [[ -n $(git -C "$dir" status --porcelain --untracked-files=no) ]]; then
        echo "Tracked changes in $dir; use a clean dependency checkout." >&2
        exit 1
    fi
    git -C "$dir" checkout --detach "$rev"
}

# The existing PX4 checkout can be reused when it is already at the pin.
if [[ -n ${OA150_PX4_DIR:-} ]]; then
    test "$(git -C "$px4" rev-parse HEAD)" = "$PX4_REV"
    test -z "$(git -C "$px4" status --porcelain --untracked-files=no)"
else
    checkout https://github.com/PX4/PX4-Autopilot.git "$PX4_REV" "$px4"
fi
git -C "$px4" submodule update --init --recursive --depth 1 --jobs "$jobs" -- \
    Tools/simulation/gz src/drivers/gps/devices src/lib/cdrstream/cyclonedds \
    src/lib/cdrstream/rosidl src/lib/events/libevents src/lib/heatshrink/heatshrink \
    src/modules/mavlink/mavlink src/modules/uxrce_dds_client/Micro-XRCE-DDS-Client
sitl="$px4/build/px4_sitl_default"
if [[ ! -f "$sitl/CMakeCache.txt" ]]; then
    cmake -G Ninja -S "$px4" -B "$sitl" -DCONFIG=px4_sitl_default -DCMAKE_BUILD_TYPE=RelWithDebInfo
fi
cmake --build "$sitl" --parallel "$jobs"

checkout https://github.com/eProsima/Micro-XRCE-DDS-Agent.git "$XRCE_REV" "$base/agent"
cmake -S "$base/agent" -B "$base/agent-build" -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX="$base/agent-install" -DUAGENT_USE_SYSTEM_FASTDDS=OFF
cmake --build "$base/agent-build" -j "$jobs"
cmake --install "$base/agent-build"

checkout https://github.com/PX4/px4_msgs.git "$PX4_MSGS_REV" "$base/ws/src/px4_msgs"
checkout https://github.com/Accelerate11/IMPACT.git "$IMPACT_REV" "$base/impact"
git -C "$base/impact" archive "$IMPACT_REV" src/xq_ego_planner src/xq_fast_lio \
    src/xq_livox_interfaces src/xq_sim_interfaces | tar -x -C "$base/ws"

source /opt/ros/humble/setup.bash
cd "$base/ws"
CMAKE_BUILD_PARALLEL_LEVEL="$jobs" colcon build --merge-install --executor sequential \
    --base-paths src/px4_msgs src/xq_ego_planner src/xq_fast_lio \
    src/xq_livox_interfaces src/xq_sim_interfaces \
    --cmake-args -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTING=OFF
cmake -S "$demo/bridge" -B "$base/bridge-build" -DCMAKE_BUILD_TYPE=Release
cmake --build "$base/bridge-build" -j "$jobs"
