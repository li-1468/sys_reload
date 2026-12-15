# PX4 SITL 备份原路径

这份备份对应 PX4-Autopilot `v1.17.0`（`d6f12ad1c4`）和当前使用的 Gazebo `ego` 场景。下表左列相对于本目录，右列的 `~` 指用户主目录。

| 备份位置 | 原始路径和恢复位置 |
| --- | --- |
| `px4_sitl_ros2.launch.py` | `~/PX4-Autopilot/launch/px4_sitl_ros2.launch.py` |
| `4001_gz_x500` | `~/PX4-Autopilot/ROMFS/px4fmu_common/init.d-posix/airframes/4001_gz_x500` |
| `sim-gazebo.../ego.sdf` | `~/.simulation-gazebo/worlds/ego.sdf` |
| `sim-gazebo.../server.config` | `~/.simulation-gazebo/server.config` |
| `sim-gazebo.../models/` | `~/.simulation-gazebo/models/` |

`sim-gazebo...` 是备份目录名。恢复时按右列放置，其中 `ego.sdf` 要放进 `worlds/`。覆盖 `4001_gz_x500` 后，用这个 PX4 源码版本重新构建 SITL。

启动文件还调用 `~/sitl_proj/gazebo_start/` 下的 `simulation-gazebo` 和 `depth_gz_bridge.py`。这两个脚本在本备份仓库的 [sitl_proj/gazebo_start](../sitl_proj/gazebo_start/) 中。Micro XRCE-DDS Agent 需要在新机器上安装，并能通过 `MicroXRCEAgent` 命令调用。

2026-12-15 已逐项对照原件。表中四个文件及 `models/` 下的 174 个文件内容一致，两个配套启动脚本也已核对。
