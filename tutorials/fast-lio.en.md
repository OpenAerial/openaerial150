# FAST-LIO deployment

[中文](fast-lio.md) | [English](fast-lio.en.md)

Status: future work, not a completed tutorial. Refer to upstream [FAST_LIO](https://github.com/hku-mars/FAST_LIO).

First select the ROS 2 adaptation and exact branch/commit. Validate the Orin NX environment, driver support for each LiDAR, point/IMU messages, timestamps, mounting orientation, and extrinsics.

Outline: version matrix → input data checks → build/run → launch configuration → calibration → fixed-data replay → mapping results and resource use → estimator integration with PX4.

Provide separate configurations and results for Mid-360S and Mid-360L. D435i is an independent optional payload, not a requirement of this LiDAR–IMU odometry path.
