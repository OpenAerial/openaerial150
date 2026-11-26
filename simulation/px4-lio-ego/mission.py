"""Fixed indoor mission for this PX4 SITL world, with a ground-truth check."""

import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import rclpy
from geometry_msgs.msg import PoseStamped
from nav_msgs.msg import Odometry
from px4_msgs.msg import (EstimatorStatusFlags, OffboardControlMode,
                          TrajectorySetpoint, VehicleCommand, VehicleLandDetected,
                          VehicleLocalPosition, VehicleOdometry, VehicleStatus)
from quadrotor_msgs.msg import PositionCommand
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from scipy.spatial.transform import Rotation
from sensor_msgs.msg import PointCloud2
from traj_utils.msg import Bspline

from scene import GOAL, OBSTACLE_CENTER, OBSTACLE_SIZE


NAN = float("nan")
ENU_TO_NED = Rotation.from_matrix([[0, 1, 0], [1, 0, 0], [0, 0, -1]])
FRD_TO_FLU = Rotation.from_matrix(np.diag([1, -1, -1]))


def xyz(p):
    return np.array([p.x, p.y, p.z])


def ned(enu):
    return [float(enu[1]), float(enu[0]), -float(enu[2])]


def enu(p):
    return np.array([p.y, p.x, -p.z])


class Mission(Node):
    def __init__(self):
        super().__init__("oa150_demo", parameter_overrides=[
            rclpy.parameter.Parameter("use_sim_time", value=True)])
        self.data = {}
        self.received = {}
        self.counts = {}
        self.phase = "initializing"
        self.phase_at = 0
        self.last_command = 0
        self.last_tracking_log = 0
        self.reason = None
        self.done = False
        self.truth_start = None
        self.clearance = float("inf")
        self.ev_samples = 0
        self.gnss_samples = 0
        self.landing_requested = False
        self.hold_position = None

        for cls, topic, name in (
            (Odometry, "/lio/odom", "lio"),
            (PointCloud2, "/cloud_registered", "cloud"),
            (PoseStamped, "/sim/truth", "truth"),
            (EstimatorStatusFlags, "/fmu/out/estimator_status_flags", "flags"),
            (VehicleStatus, "/fmu/out/vehicle_status_v1", "status"),
            (VehicleLandDetected, "/fmu/out/vehicle_land_detected", "land"),
            (VehicleLocalPosition, "/fmu/out/vehicle_local_position", "local"),
            (Bspline, "/planning/bspline", "plan"),
            (PositionCommand, "/position_cmd", "setpoint"),
        ):
            qos = 10 if name in ("plan", "setpoint") else qos_profile_sensor_data
            self.create_subscription(cls, topic, lambda msg, key=name: self.receive(key, msg), qos)
        self.vision = self.create_publisher(VehicleOdometry, "/fmu/in/vehicle_visual_odometry", 10)
        self.planner_odom = self.create_publisher(Odometry, "/demo/planner_odom", 10)
        self.offboard = self.create_publisher(OffboardControlMode, "/fmu/in/offboard_control_mode", 10)
        self.trajectory = self.create_publisher(TrajectorySetpoint, "/fmu/in/trajectory_setpoint", 10)
        self.command = self.create_publisher(VehicleCommand, "/fmu/in/vehicle_command", 10)
        self.goal = self.create_publisher(PoseStamped, "/demo/goal", 10)
        self.create_timer(0.05, self.tick)

    @property
    def now(self):
        return self.get_clock().now().nanoseconds

    def receive(self, key, msg):
        self.data[key] = msg
        self.received[key] = self.now
        self.counts[key] = self.counts.get(key, 0) + 1
        if key == "lio":
            self.on_lio(msg)
        elif key == "flags" and self.phase in ("takeoff", "planning", "tracking"):
            self.ev_samples += int(msg.cs_ev_pos)
            self.gnss_samples += int(msg.cs_gnss_pos or msg.cs_gnss_vel)
        elif key == "truth" and self.phase in ("takeoff", "planning", "tracking", "landing"):
            distance = np.maximum(np.abs(xyz(msg.pose.position) - OBSTACLE_CENTER)
                                  - np.array(OBSTACLE_SIZE) / 2, 0)
            self.clearance = min(self.clearance, float(np.linalg.norm(distance)))

    def on_lio(self, msg):
        p = msg.pose.pose.position
        q = msg.pose.pose.orientation
        quat = [q.x, q.y, q.z, q.w]
        sample = msg.header.stamp.sec * 10**9 + msg.header.stamp.nanosec
        if (not np.isfinite(xyz(p)).all() or np.linalg.norm(xyz(p)) > 14
                or not np.isfinite(quat).all()
                or abs(np.linalg.norm(quat) - 1) > 0.05 or not -0.02 <= (self.now-sample)/1e9 <= 0.4):
            self.received.pop("lio", None)
            return
        vision = VehicleOdometry()
        vision.timestamp = self.now // 1000
        vision.timestamp_sample = sample // 1000
        vision.pose_frame = VehicleOdometry.POSE_FRAME_NED
        vision.position = ned(xyz(p))
        map_from_body = Rotation.from_quat(quat)
        x, y, z, w = (ENU_TO_NED * map_from_body * FRD_TO_FLU).as_quat()
        vision.q = [w, x, y, z]
        vision.velocity = [NAN] * 3
        vision.angular_velocity = [NAN] * 3
        vision.position_variance = [0.0025] * 3
        vision.orientation_variance = [0.0025] * 3
        vision.velocity_variance = [NAN] * 3
        self.vision.publish(vision)

        # FAST-LIO publishes child-frame twist. EGO expects map-frame velocity.
        v = map_from_body.apply(xyz(msg.twist.twist.linear))
        msg.twist.twist.linear.x, msg.twist.twist.linear.y, msg.twist.twist.linear.z = map(float, v)
        self.planner_odom.publish(msg)

    def fresh(self, key, seconds=0.6):
        return key in self.received and 0 <= self.now - self.received[key] < seconds * 1e9

    def state(self, phase):
        self.phase, self.phase_at = phase, self.now
        self.get_logger().info(phase)

    def send_command(self, command, p1=0.0, p2=0.0):
        msg = VehicleCommand(timestamp=self.now // 1000, command=command,
                             param1=float(p1), param2=float(p2),
                             param5=NAN, param6=NAN, param7=NAN,
                             target_system=1, target_component=1,
                             source_system=255, source_component=191, from_external=True)
        self.command.publish(msg)

    def set_position(self, point):
        stamp = self.now // 1000
        self.offboard.publish(OffboardControlMode(timestamp=stamp, position=True))
        self.trajectory.publish(TrajectorySetpoint(
            timestamp=stamp, position=ned(point), velocity=[NAN]*3, acceleration=[NAN]*3,
            jerk=[NAN]*3, yaw=math.pi/2, yawspeed=NAN))

    def abort(self, reason):
        if self.reason is None:
            self.reason = reason
            self.get_logger().error(reason)
        if self.phase != "landing":
            self.state("landing")

    def tick(self):
        status = self.data.get("status")
        local = self.data.get("local")
        flags = self.data.get("flags")
        armed = status and status.arming_state == VehicleStatus.ARMING_STATE_ARMED
        offboard = status and status.nav_state == VehicleStatus.NAVIGATION_STATE_OFFBOARD
        elapsed = (self.now-self.phase_at) / 1e9
        ready = (all(self.fresh(key, 1.5) for key in ("lio", "cloud", "local", "flags", "truth", "status"))
                 and local.xy_valid and local.z_valid and flags.cs_ev_pos
                 and not (flags.cs_gnss_pos or flags.cs_gnss_vel))
        if self.phase == "initializing":
            if ready and self.counts["lio"] >= 20 and self.now > 4e9:
                self.truth_start = xyz(self.data["truth"].pose.position)
                self.state("offboard_preflight")
            return
        if self.phase == "landing":
            if armed and self.now - self.last_command > 1e9:
                self.send_command(VehicleCommand.VEHICLE_CMD_NAV_LAND)
                self.last_command = self.now
                self.landing_requested = True
            if (self.fresh("status", 2.0) and not armed and self.fresh("land", 2.0)
                    and self.data["land"].landed):
                self.state("landed")
                self.done = True
            return
        if self.phase == "offboard_preflight":
            # Stream the current position before enabling Offboard.
            self.set_position((0.0, 0.0, 0.0))
            if armed and offboard:
                self.state("takeoff")
            elif elapsed > 18.0:
                self.abort("PX4 did not arm in Offboard")
            elif ready and elapsed > 1.5 and self.now - self.last_command > 1e9:
                if not offboard:
                    self.send_command(VehicleCommand.VEHICLE_CMD_DO_SET_MODE, 1, 6)
                else:
                    self.send_command(VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM, 1)
                self.last_command = self.now
            return
        if not ready or not armed or not offboard:
            self.abort("Lost localization, EV fusion, or Offboard state")
            return
        lift = (0.0, 0.0, GOAL[2])
        if self.phase in ("takeoff", "planning"):
            self.set_position(lift)
            if self.phase == "takeoff" and elapsed > 2.5 and np.linalg.norm(enu(local)-lift) < 0.20:
                if self.goal.get_subscription_count():
                    target = PoseStamped()
                    target.header.frame_id = "map"
                    target.header.stamp = self.get_clock().now().to_msg()
                    target.pose.position.x, target.pose.position.y, target.pose.position.z = GOAL
                    target.pose.orientation.w = 1.0
                    self.goal.publish(target)
                    self.state("planning")
            elif self.phase == "planning" and self.fresh("setpoint") and self.counts.get("plan", 0):
                self.state("tracking")
            elif elapsed > 18:
                self.abort(f"Timed out during {self.phase}")
            return
        if self.phase == "tracking":
            if elapsed > 65:
                self.abort("Tracking did not reach the goal in 65 simulation seconds")
                return
            if not self.fresh("setpoint", 0.6):
                age = (self.now-self.received["setpoint"]) / 1e9
                if not 0.0 <= age < 2.5:
                    self.abort(f"EGO position command became stale ({age:.2f}s)")
                    return
                if self.hold_position is None:
                    self.hold_position = enu(local)
                    self.get_logger().warning("Waiting for EGO position command at current position")
                self.set_position(self.hold_position)
                return
            self.hold_position = None
            point = xyz(self.data["setpoint"].position)
            if not np.isfinite(point).all() or np.linalg.norm(point-enu(local)) > 1.5:
                self.abort("Invalid EGO setpoint or excessive tracking error")
                return
            self.set_position(point)
            if self.now - self.last_tracking_log >= 3e9:
                self.last_tracking_log = self.now
                self.get_logger().info(
                    f"t={elapsed:.1f}s ENU={enu(local).round(2).tolist()} "
                    f"cmd={point.round(2).tolist()}")
            if np.linalg.norm(enu(local)-GOAL) < 0.22 and np.linalg.norm([local.vx, local.vy, local.vz]) < 0.22:
                truth_error = np.linalg.norm(xyz(self.data["truth"].pose.position)-self.truth_start-GOAL)
                self.goal_error = float(truth_error)
                self.state("landing")

    def result(self):
        error = getattr(self, "goal_error", None)
        passed = (self.done and self.reason is None and self.landing_requested
                  and error is not None and error < 0.40 and self.clearance > 0.32
                  and self.ev_samples > 10 and self.gnss_samples == 0)
        return {
            "pass": bool(passed), "phase": self.phase, "reason": self.reason,
            "goal_error_m": error, "min_obstacle_clearance_m": (
                self.clearance if math.isfinite(self.clearance) else None),
            "ev_fusion_samples": self.ev_samples, "gnss_fusion_samples": self.gnss_samples,
            "messages": self.counts,
        }


def main():
    result_path = Path(sys.argv[1])
    rclpy.init(args=[])
    mission = Mission()
    deadline = time.monotonic() + 240
    try:
        while rclpy.ok() and not mission.done and time.monotonic() < deadline:
            rclpy.spin_once(mission, timeout_sec=0.2)
        if not mission.done and not mission.reason:
            mission.reason = f"Wall-clock timeout in {mission.phase}"
    finally:
        result = mission.result()
        result_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        mission.destroy_node()
        rclpy.try_shutdown()
    print(json.dumps(result))
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
