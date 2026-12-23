# PX4 simulation and flight firmware

[中文](README.md) · [English](README.en.md)

The [indoor demo](../../simulation/px4-lio-ego/README.en.md) pins PX4 v1.16.0 for reproducibility. Its [build script](../../simulation/px4-lio-ego/setup.sh) builds `px4_sitl_default` for a PC. [deps.sh](../../simulation/px4-lio-ego/deps.sh) lists the exact source revisions.

The [hardware design](../../hardware/commercial-modules/README.en.md) uses a MicoAir743v2. The repository has no bench-validated firmware image or parameter set for this board. Check the hardware revision, bootloader and firmware target against the [MicoAir743v2 manual](https://micoair.com/en/docs/flight-controller/micoair743/micoair743v2-flight-controller-manual). Document the interfaces used by the AM32 70A four-in-one ESC, TRS air unit, MTF-01 optical flow sensor and companion computer.

[PX4 and ROS 2 communication checks](../../tutorials/px4-ros2.en.md) · [Power and signals](../../hardware/wiring/README.en.md)
