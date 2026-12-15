# Ubuntu 重装迁移记录

这个仓库保存了在 Ubuntu 24.04 / ROS 2 Jazzy 上使用的工作区和 PX4 SITL 仿真备份，供重装后恢复和验证。

| 目录 | 用途 |
| --- | --- |
| [kr_map_ws](kr_map_ws/) | 地图读取与生成。`param_env` 自带地图数据，可以在 RViz2 中查看。[项目说明](kr_map_ws/src/kr_param_map/README.md) |
| [ros2_px4_ws](ros2_px4_ws/) | PX4 的 ROS 2 接口工作区。`px4_msgs` 定义消息和服务，`px4_ros_com` 提供发布和订阅示例。 |
| [px4_ego](px4_ego/) | PX4 与 EGO-Planner 联调使用的 Python 状态机和轨迹指令节点。[启动说明](px4_ego/README.md) |
| [sitl_proj](sitl_proj/) | PX4 SITL、Gazebo 和 EGO-Planner 的仿真工程，包含 EGO 工作区、场景、启动配置和排错记录。[仿真说明](sitl_proj/sitl_docs/ego-planner-ros2-sim/README.md) |
| [px4_docs](px4_docs/) | PX4 v1.17.0 的 SITL 启动文件、`gz_x500` 机型配置，以及 Gazebo 的 `ego` 场景、服务端配置和模型。[原始路径与恢复说明](px4_docs/README.md) |

## 重装后恢复

1. 安装 ROS 2 Jazzy，加载 `/opt/ros/jazzy/setup.bash`。进入要恢复的工作区，补齐依赖后运行 `colcon build`，再加载 `install/setup.bash`。
2. 地图演示可运行 `ros2 launch param_env read_grid_map.launch.py`，同时打开 RViz2。
3. 联调 PX4 时，准备匹配的 PX4 源码、Gazebo 和 Micro XRCE-DDS Agent，将启动文件、机型配置和仿真资源放回对应路径并重新构建 SITL，再按 `sitl_proj` 的说明启动。[SITL 文件恢复路径](px4_docs/README.md)

各工作区的 `build/`、`install/` 和构建日志可重新生成。VS Code 配置里的绝对路径按新系统的实际目录调整。
