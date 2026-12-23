# MID-360 point cloud and IMU checks

[中文](lidar.md) · [English](lidar.en.md)

The [hardware design](../hardware/commercial-modules/README.en.md) places one Livox MID-360 on top of the aircraft and connects it to the Orin NX over Ethernet. See [power and signals](../hardware/wiring/README.en.md) for the interfaces.

Hardware validation is pending. Use the [Livox ROS Driver 2 documentation](https://github.com/Livox-SDK/livox_ros_driver2) for these checks.

1. Record the sensor firmware, driver version, network interface, host and lidar addresses. Check the receive ports for point clouds and IMU data.
2. Run `ros2 topic list -t` in the ROS 2 environment to identify topics and message types. For Livox custom messages, inspect the frame’s `timebase` and each point’s `offset_time`. For PointCloud2, confirm the localization software reads the correct per-point time field and units.
3. Record both streams together. Check for clock reversals and gaps, and verify that IMU samples cover each scan interval.

The [simulation bridge](../simulation/px4-lio-ego/bridge/bridge.cpp) forwards Gazebo clouds. Real scan timing needs a separate test. Continue with the [FAST-LIO2 input checks](fast-lio.en.md).
