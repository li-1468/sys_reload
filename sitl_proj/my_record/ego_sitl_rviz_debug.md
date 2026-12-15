# EGO SITL 地图与 2D Goal 排查记录

2026-11-20 · Ubuntu 24.04 / ROS 2 Jazzy / PX4 1.17 SITL / Gazebo Harmonic

## 已定位的问题和处理

- **障碍物投影偏移。** 当前工作区 `~/sitl_proj/ego_ws` 的源码已使用 OAK-D Lite 内参，但 `ros2 launch` 读取的 `install` 副本还在用旧的 RealSense 参数。旧主点甚至超出了 320×240 深度图。单独重建 `ego_planner` 后，实测生效值为 `cx=159.5、cy=119.5、fx=fy=216.25`。
- **目标超出地图边界。** 原默认地图为 10×10 m，X 范围约为 ±5 m。曾在 RViz 点到 `x=9.09 m`，EGO 的碰撞查询会把越界点当作占用。将 `single_uav_gazebo.launch.py` 的默认地图改为 40×30×4 m，并保留 XY 尺寸的命令行覆盖。
- **地图空白。** 有一次 RViz 已打开，而 EGO 规划器未启动，`/drone_0_grid/grid_map/occupancy_inflate` 的发布者数量为 0。启动规划器后看 RViz 的 `map inflate`。本次排查未修改 RViz 配置。
- **点 2D Goal 后飞机悬停。** RViz 已发出 `/goal_pose`，但控制脚本日志只收到 `t`，仍在发布起飞驻留指令。悬停后在 `mode_key.py` 输入 `o`，再用 RViz 点附近的空旷目标。闭环复测中，`t` 下 EGO 已发布轨迹、飞机仍悬停，切到 `o` 后成功跟踪约 1 m 外的目标，水平误差降到约 0.21 m。

## 构建与核对

在新终端使用当前工作区 `~/sitl_proj/ego_ws`。

```bash
cd ~/sitl_proj/ego_ws
source /opt/ros/jazzy/setup.bash
colcon build --packages-select ego_planner
source install/setup.bash
ros2 pkg prefix ego_planner
ros2 launch ego_planner single_uav_gazebo.launch.py
```

在另一个加载了同一工作区的终端检查运行状态。

```bash
ros2 param dump /drone_0_ego_planner_node | grep -E 'grid_map/(map_size_[xyz]|[cf][xy])'
ros2 topic info /drone_0_grid/grid_map/occupancy_inflate
ros2 topic hz /drone_0_planning/pos_cmd
```

## 查看地图时的差异

Gazebo 场景已恢复原仓库布局，本地 SDF 仍有一根柱子的初始 Y 坐标相差 0.20 m。对照时在 RViz 用俯视查看 `map inflate`，它显示相机观测到的局部膨胀占据点云。实测 Gazebo 出生点 `(-6, 0)` 对应 MAVROS 局部坐标约 `(0, 0)`，本次轴向一致，可用 `RViz X ≈ Gazebo X + 6 m` 找同一根柱子。

已验证固定机位下点云能分辨出独立障碍区域，以及短程目标的闭环跟踪。飞行转向后是否会出现障碍物重影仍待验证，如有重影，优先排查深度图与里程计的时间同步和相机安装外参。
