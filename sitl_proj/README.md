# px4-sitl-gazebo-ego   2026.11.28
主要问题
（1）cv_bridge.h .hpp 使用问题
(2) px4版本问题，px4_msg COLCON_IGNORE
(3) 相机内外参问题 改了但似乎仿真还是不行，rviz显示错误，似乎是坐标对齐问题
（4）增加一行参数，可以控制QGC的需要与否


# px4-sitl-gazebo-ego

## 0. Envirouments:
- Ubuntu24.04

- ROS2 Jazzy

- PX4 Firmware (1.17.0,) and px4_msgs (v1.17) (please follow this guide: [PX4-ROS2-Guide](https://docs.px4.io/main/zh/ros2/user_guide))

- QGroundControl V5.0.8

- Gazebo Harmonic (gz-sim 8.10)

- Micro XRCE Agent

- Mavros2
