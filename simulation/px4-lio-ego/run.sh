#!/usr/bin/env bash
set -eo pipefail
demo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
source "$demo/deps.sh"
base=${OA150_SIM_HOME:-"$HOME/.cache/oa150-demo"}
px4=${OA150_PX4_DIR:-"$base/px4"}
build="$px4/build/px4_sitl_default"
models="$px4/Tools/simulation/gz/models"
agent="$base/agent-install/bin/MicroXRCEAgent"
bridge="$base/bridge-build/oa150_gz_bridge"
mode=${1:---headless}
build_option=${2:-}
usage() {
    echo "Usage: bash run.sh [--headless|--gui] [--build-if-needed]"
}
if [[ "$mode" == "--help" ]]; then
    usage
    exit 0
fi
if (( $# > 2 )) || [[ -n "$build_option" && "$build_option" != "--build-if-needed" ]]; then
    usage >&2
    exit 2
fi
case "$mode" in
    --headless|--gui) ;;
    *) usage >&2; exit 2 ;;
esac
if [[ "$mode" == "--gui" && -z ${DISPLAY:-} && -z ${WAYLAND_DISPLAY:-} ]]; then
    echo "Gazebo GUI needs a desktop session or WSLg. Use --headless without a display." >&2
    exit 1
fi
check_programs() {
    local program
    for program in "$build/bin/px4" "$agent" "$bridge" \
        "$base/ws/install/lib/xq_fast_lio/fastlio_mapping" \
        "$base/ws/install/lib/ego_planner/ego_planner_node" \
        "$base/ws/install/lib/ego_planner/traj_server"; do
        if [[ ! -x "$program" ]]; then
            echo "Missing $program." >&2
            return 1
        fi
    done
}
if ! check_programs; then
    if [[ "$build_option" != "--build-if-needed" ]]; then
        echo "Run bash setup.sh first." >&2
        exit 1
    fi
    echo "Building the simulation dependencies."
    bash "$demo/setup.sh"
    check_programs
fi
if [[ $(git -C "$px4" rev-parse HEAD) != "$PX4_REV" ]]; then
    echo "PX4 checkout is not at the demo revision ($PX4_REV)." >&2
    exit 1
fi
# Source both environments before limiting discovery to the demo's domain.
source /opt/ros/humble/setup.bash
source "$base/ws/install/local_setup.bash"
export ROS_DOMAIN_ID=${OA150_ROS_DOMAIN_ID:-76}
export ROS_LOCALHOST_ONLY=0
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
export CYCLONEDDS_URI='<CycloneDDS><Domain><General><MaxMessageSize>1400B</MaxMessageSize><FragmentSize>1024B</FragmentSize></General></Domain></CycloneDDS>'
export PYTHONDONTWRITEBYTECODE=1
export LP_NUM_THREADS=${LP_NUM_THREADS:-2}
if grep -qi microsoft /proc/sys/kernel/osrelease; then
    export LIBGL_ALWAYS_SOFTWARE=${LIBGL_ALWAYS_SOFTWARE:-1}
fi
export PX4_UXRCE_DDS_PORT=${OA150_XRCE_PORT:-20280}
export PX4_UXRCE_DDS_NS=""
export PX4_SYS_AUTOSTART=4001 PX4_SIM_MODEL=gz_x500 PX4_GZ_STANDALONE=1
export PX4_GZ_WORLD=oa150_room PX4_GZ_MODEL_NAME=x500_0
export PX4_PARAM_EKF2_GPS_CTRL=0 PX4_PARAM_EKF2_EV_CTRL=11 PX4_PARAM_EKF2_HGT_REF=3
export PX4_PARAM_EKF2_MAG_TYPE=5
export PX4_PARAM_SYS_HAS_GPS=0 PX4_PARAM_SIM_GPS_USED=0
export PX4_PARAM_UXRCE_DDS_SYNCT=0 PX4_PARAM_COM_DISARM_LAND=2
export PX4_PARAM_COM_RCL_EXCEPT=4

exec 9>"$base/run.lock"
flock -n 9 || { echo "An OA150 demo is already running in $base." >&2; exit 1; }
ulimit -c 0
mkdir -p "$base/runs"
run=$(mktemp -d "$base/runs/run.XXXXXXXX")
echo "Run and logs: $run"
mkdir "$run/px4"
cp -a "$build/etc" "$run/px4-etc"
# Override X500's GCS requirement after its airframe defaults, in SITL only.
printf '\nparam set NAV_DLL_ACT 0\n' >> "$run/px4-etc/init.d-posix/airframes/4001_gz_x500"
python3 "$demo/scene.py" "$models" "$run"
export GZ_PARTITION="oa150_${USER}_${run##*.}"
export GZ_SIM_RESOURCE_PATH="$run/models:$models${GZ_SIM_RESOURCE_PATH:+:$GZ_SIM_RESOURCE_PATH}"

pids=()
cleanup() {
    local pid
    trap - EXIT
    if [[ -n ${gui_pid:-} ]]; then pids+=("$gui_pid"); fi
    for pid in "${pids[@]}"; do kill -TERM -- "-$pid" 2>/dev/null || true; done
    sleep 1
    for pid in "${pids[@]}"; do kill -KILL -- "-$pid" 2>/dev/null || true; done
    wait || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
start() {
    local name=$1
    shift
    setsid "$@" >"$run/$name.log" 2>&1 < /dev/null 9>&- &
    pids+=("$!")
}

start gazebo gz sim -s -r --headless-rendering "$run/room.sdf"
if [[ "$mode" == "--gui" ]]; then
    setsid gz sim -g >"$run/gui.log" 2>&1 < /dev/null 9>&- &
    gui_pid=$!
fi
start agent env LD_LIBRARY_PATH="$base/agent-install/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}" \
    "$agent" udp4 -p "$PX4_UXRCE_DDS_PORT" -v 4
start bridge "$bridge"
start px4 "$build/bin/px4" -d "$run/px4-etc" -w "$run/px4"
start fastlio "$base/ws/install/lib/xq_fast_lio/fastlio_mapping" \
    --ros-args --params-file "$demo/fast_lio.yaml"
start ego "$base/ws/install/lib/ego_planner/ego_planner_node" \
    --ros-args --params-file "$demo/ego.yaml" \
    -r odom_world:=/demo/planner_odom -r grid_map/odom:=/demo/planner_odom \
    -r grid_map/cloud:=/cloud_registered -r planning/bspline:=/planning/bspline
start trajectory "$base/ws/install/lib/ego_planner/traj_server" \
    --ros-args -p use_sim_time:=true -p traj_server/time_forward:=1.0 \
    -r planning/bspline:=/planning/bspline
start mission python3 -u "$demo/mission.py" "$run/result.json"
mission_pid=${pids[-1]}

status=0
wait -n -p finished "${pids[@]}" || status=$?
if [[ ${finished:-} != "$mission_pid" ]]; then
    echo "A simulator or ROS process exited before the mission. See $run/*.log." >&2
    exit 1
fi
cat "$run/mission.log"
exit "$status"
