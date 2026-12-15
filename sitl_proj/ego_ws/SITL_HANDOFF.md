# PX4 SITL 与 EGO-Planner 交接

整理于 2026-12-15，日志时间为 Asia/Shanghai。环境为 Ubuntu 24.04、ROS 2 Jazzy、PX4 1.17 和 Gazebo Harmonic。参考 [ego-planner-ros2-sim](https://github.com/DongnanHu6556/ego-planner-ros2-sim)。

## 架构和当前代码

- Gazebo 的深度图经 `ros_gz_bridge` 和 `gazebo_start/depth_gz_bridge.py` 转成 `/depth_camera_bestef`。EGO 的 `GridMap` 将深度图与 MAVROS 的 `/mavros/local_position/odom` 近似时间同步，构建局部膨胀占据地图。
- RViz 的 `/goal_pose` 触发 EGO 局部规划。当前以 RViz 目标的 XY 和固定高度 1 m 生成目标。B 样条由 `traj_server` 采样并发布到 `/drone_0_planning/pos_cmd`。
- `~/px4_ego` 中的 `px4_ego_py` 将 ENU 参考值转成 NED，经 Micro XRCE-DDS 发给 PX4。`t` 请求解锁和 Offboard 并保持起飞设定点，`o` 收到规划指令后才转发轨迹。
- 控制器已合并单终端键盘输入。运行 `ros2 run px4_ego_py offboard_control_test` 后直接按键。键位说明启动时显示一次，状态变化时打印 ROS 2 原生 INFO。跟踪日志默认 2 Hz，启动参数 `--ros-args -p offboard_log_hz:=5.0` 可调到 5 Hz，控制循环为 50 Hz。两处 QoS 均使用 `KEEP_LAST(10)`。剩余的 `package.xml` 和 `setup.cfg` 不依赖已删除的 `px4_ego_bringup` 和 `px4_auto_takeoff_offboard`。
- 构建、键盘、ROS 日志和 QoS 启动警告的修复已在隔离 ROS 域验证。带柱子的 SITL 结果由用户报告并用日志复盘。

## 两次 SITL 测试

1. 第一轮点了 RViz 目标，未按 `o`。PX4 已在 Offboard，ULog 显示飞机仍跟踪约 0.9 m 高的固定起飞驻留点。现有规划日志不能确认这一轮是否已生成轨迹。
2. 第二轮按 `o` 后，16:15:25.863 开始转发 EGO 设定值。16:15:34.155，EGO 的重规划失败，预测原轨迹约 0.15 s 后进入地图占据区并触发紧急停止。此时实际水平速度约 0.41 m/s。ULog 在 16:15:34.310 首次采到固定位置、零速度设定值，告警后飞机仍向前移动约 0.15 m。16:15:34.977，EGO 报告飞机位于障碍区。用户观察到撞柱。日志无法确定物理接触的精确时刻。
3. `offboard velocity` 日志也会在零速度停止设定值被转发时出现。判断是否仍在移动要看 ULog 里的实际速度和设定速度。

## 待验证

- 相机外参。Gazebo 的 `x500_depth/model.sdf` 把相机装在相对 `base_link` 的 `(0.12, 0.03, 0.242) m`。EGO 在 `planner/plan_env/src/library/grid_map.cpp` 用零平移初始化 `cam2body_`，订阅的 `/vins_estimator/extrinsic` 可覆盖它。先确认运行时使用的相机到机体系平移和旋转。
- 深度图与里程计的时间同步。`depth_gz_bridge.py` 用转发时刻覆盖原始深度图时间戳。先记录涉及时钟和两路消息的时间差，再比较固定机位和原地转向时同一根柱子在膨胀地图中的位置。
- 撞柱根因待复测。建议同时保留 `/depth_camera`、`/depth_camera_bestef`、`/mavros/local_position/odom`、`/drone_0_grid/grid_map/occupancy_inflate`、`/drone_0_planning/pos_cmd` 和 PX4 ULog。

## 换机器时一起带走的文件

以下路径以旧机器的用户目录为起点，新机器需按实际目录调整。

| 内容 | 旧机器路径 |
| --- | --- |
| EGO 源码和本地配置改动 | `~/sitl_proj/ego_ws/src/ego-swarm-ros2/` |
| Python 控制器源码和包配置 | `~/px4_ego/src/px4_ego_py/` |
| 深度转发和 Gazebo 启动脚本 | `~/sitl_proj/gazebo_start/` |
| PX4 总启动脚本 | `~/PX4-Autopilot/launch/px4_sitl_ros2.launch.py` |
| Gazebo 场景和相机安装 | `~/.simulation-gazebo/worlds/ego.sdf`、`~/.simulation-gazebo/models/x500_depth/model.sdf` |
| 前期排查记录 | `~/sitl_proj/my_record/ego_sitl_rviz_debug.md` |
| 两轮 PX4 ULog | `~/PX4-Autopilot/build/px4_sitl_default/rootfs/0/log/2026-12-15/08_12_21.ulg` 和同目录的 `08_14_34.ulg` |
| 第二轮 EGO 与控制日志 | `~/.ros/log/ego_planner_node_57505_1797322500930.log` 和 `~/.ros/log/python3_57150_1797322476276.log` |

控制器和 EGO 都有本地改动，迁移时要带上当前工作树。需要重新运行仿真时，在新机器重新构建 ROS 工作区。SITL 分析需要的原始日志可单独复制到新项目下的 `logs/`，保留文件名即可。
