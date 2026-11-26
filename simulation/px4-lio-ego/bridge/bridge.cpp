#include <geometry_msgs/msg/pose_stamped.hpp>
#include <gz/msgs/clock.pb.h>
#include <gz/msgs/imu.pb.h>
#include <gz/msgs/pointcloud_packed.pb.h>
#include <gz/msgs/pose_v.pb.h>
#include <gz/transport/Node.hh>
#include <rclcpp/rclcpp.hpp>
#include <rosgraph_msgs/msg/clock.hpp>
#include <sensor_msgs/msg/imu.hpp>
#include <sensor_msgs/msg/point_cloud2.hpp>

namespace {
builtin_interfaces::msg::Time stamp(const gz::msgs::Time &time)
{
  builtin_interfaces::msg::Time result;
  result.sec = time.sec();
  result.nanosec = time.nsec();
  return result;
}

class Bridge : public rclcpp::Node
{
public:
  Bridge() : Node("oa150_gz_bridge")
  {
    const auto qos = rclcpp::SensorDataQoS();
    clock_ = create_publisher<rosgraph_msgs::msg::Clock>("/clock", rclcpp::ClockQoS());
    imu_ = create_publisher<sensor_msgs::msg::Imu>("/sim/imu", qos);
    points_ = create_publisher<sensor_msgs::msg::PointCloud2>("/sim/lidar", 10);
    truth_ = create_publisher<geometry_msgs::msg::PoseStamped>("/sim/truth", qos);
    if (!gz_.Subscribe("/world/oa150_room/clock", &Bridge::clock, this) ||
        !gz_.Subscribe("/oa150/imu", &Bridge::imu, this) ||
        !gz_.Subscribe("/oa150/lidar/points", &Bridge::points, this) ||
        !gz_.Subscribe("/world/oa150_room/dynamic_pose/info", &Bridge::truth, this)) {
      throw std::runtime_error("Cannot subscribe to Gazebo topics");
    }
  }

private:
  void clock(const gz::msgs::Clock &in)
  {
    rosgraph_msgs::msg::Clock out;
    out.clock = stamp(in.sim());
    clock_->publish(out);
  }

  void imu(const gz::msgs::IMU &in)
  {
    // Let the dropped model settle on its landing gear before LIO initializes.
    if (in.header().stamp().sec() < 4) {
      return;
    }
    sensor_msgs::msg::Imu out;
    out.header.stamp = stamp(in.header().stamp());
    out.header.frame_id = "body";
    out.orientation_covariance[0] = -1.0;
    out.angular_velocity.x = in.angular_velocity().x();
    out.angular_velocity.y = in.angular_velocity().y();
    out.angular_velocity.z = in.angular_velocity().z();
    out.linear_acceleration.x = in.linear_acceleration().x();
    out.linear_acceleration.y = in.linear_acceleration().y();
    out.linear_acceleration.z = in.linear_acceleration().z();
    imu_->publish(out);
  }

  void points(const gz::msgs::PointCloudPacked &in)
  {
    if (in.header().stamp().sec() < 5) {
      return;
    }
    sensor_msgs::msg::PointCloud2 out;
    out.header.stamp = stamp(in.header().stamp());
    out.header.frame_id = "lidar";
    out.height = in.height();
    out.width = in.width();
    out.is_bigendian = in.is_bigendian();
    out.is_dense = in.is_dense();
    out.point_step = in.point_step();
    out.row_step = in.row_step();
    for (const auto &field : in.field()) {
      auto &converted = out.fields.emplace_back();
      converted.name = field.name();
      converted.offset = field.offset();
      // Gazebo's enum starts at zero, ROS PointField starts at one.
      converted.datatype = static_cast<uint8_t>(field.datatype() + 1);
      converted.count = field.count();
    }
    out.data.assign(in.data().begin(), in.data().end());
    points_->publish(out);
  }

  void truth(const gz::msgs::Pose_V &in)
  {
    for (const auto &pose : in.pose()) {
      if (pose.name() != "x500_0") {
        continue;
      }
      geometry_msgs::msg::PoseStamped out;
      out.header.stamp = stamp(in.header().stamp());
      out.header.frame_id = "gazebo_world";
      out.pose.position.x = pose.position().x();
      out.pose.position.y = pose.position().y();
      out.pose.position.z = pose.position().z();
      out.pose.orientation.w = pose.orientation().w();
      out.pose.orientation.x = pose.orientation().x();
      out.pose.orientation.y = pose.orientation().y();
      out.pose.orientation.z = pose.orientation().z();
      truth_->publish(out);
      break;
    }
  }

  rclcpp::Publisher<rosgraph_msgs::msg::Clock>::SharedPtr clock_;
  rclcpp::Publisher<sensor_msgs::msg::Imu>::SharedPtr imu_;
  rclcpp::Publisher<sensor_msgs::msg::PointCloud2>::SharedPtr points_;
  rclcpp::Publisher<geometry_msgs::msg::PoseStamped>::SharedPtr truth_;
  gz::transport::Node gz_;
};
}  // namespace

int main(int argc, char **argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<Bridge>());
  rclcpp::shutdown();
  return 0;
}
