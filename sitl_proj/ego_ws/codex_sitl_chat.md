# Codex conversation

## User

我刚进行行了无人机px4的sitl仿真，使用了状态机，ego——planner规划器，先分析下我的大致框架。另外我的代码参考的是https://github.com/DongnanHu6556/ego-planner-ros2-sim仓库

## Assistant

我会先梳理工作区的启动入口、状态机和 EGO-Planner，再对照你给的参考仓库，画出从目标输入到 PX4 控制的链路。

## Activity

    mcp tool: codex_apps/github.fetch_file({"repository_full_name":"DongnanHu6556/ego-planner-ros2-sim","path":"README.md"}) · Completed
    Action completed.
    structured result: {"content":"# ego-planner-ros2-sim\nDescription of ego planner ros2 simulation in gazebo\n\n## 0. Precondition:\n\n- Ubuntu22.04\n\n- ROS2 Humble\n\n- PX4 Firmware (>= 1.14.0,) and px4_msgs (please follow this guide: [PX4-ROS2-Guide](https://docs.px4.io/main/zh/ros2/user_guide))\n\n- QGroundControl\n\n- Gazebo Harmonic (Tips: use `sudo apt-get install ros-humble-ros-gzharmonic`. The command `sudo apt-get install gz-harmonic` may lead to problems of gz_bridge at following steps)\n\n- Micro XRCE Agent\n\n- Mavros2\n\n## 1. PX4 Gazebo Simulation Setup\n\n### 1.1 PX4 Simulation Launch File Location\n```\ngit clone https://github.com/DongnanHu6556/ego-planner-ros2-sim.git\ncd ./ego-planner-ros2-sim\ncp px4_sitl_ros2.launch.py <your_px4_path>/PX4-Autopilot/launch\n```\n\n### 1.2 Gazebo Related Script Location\n```\nmkdir -p ~/ros_proj/gazebo_start\ncp simulation-gazebo depth_gz_bridge.py ~/ros_proj/gazebo_start\n# This command is used to download worlds and models in .simulation-gazebo\ncd ~/ros_proj/gazebo_start && python3 simulation-gazebo\n# Then you can put your world and models in .simulation-gazebo. Here I provide my world file ego.sdf\ncd ~/ego-planner-ros2-sim\ncp ego.sdf ~/.simulation-gazebo/worlds\n```\nThen change `simulation-gazebo` file:\n\nIn line 18 `parser.add_argument('--world', help='World to run in Gazebo', required=False, default=\"default\")`, change the world name form `\"default\"` to `\"ego\"`\n\n### 1.3 Launch PX4 Gazebo Simulation\n```\n# Please notice your launch path\nros2 launch ./PX4-Autopilot/launch/px4_sitl_ros2.launch.py\n```\nThen you can see the interface:\n<img width=\"1827\" height=\"1039\" alt=\"ego-sim-screenshot\" src=\"https://github.com/user-attachments/assets/7c34ff3f-3833-4d82-8ea5-47a7cb982e16\" />\n\n## 2. PX4 Control Fsm\nThis package is designed to send the Ego Planner’s trajectory to the PX4 low-level controller, while also providing state management. The topics are transmitted via the Micro XRCE Agent.\nPlease follow this link to install the package: https://github.com/DongnanHu6556/px4_ego/tree/main\n```\nros2 run px4_ego_py offboard_control_test\ncd px4_ego\npython3 mode_key.py \n```\n- Firstly, input 't' in keyboard terminal to make the drone takeoff.\n- Secoundly, when hovering at the desire height, inputting 'o' to switch the drone to Offboard mode.\n- Then, the drone will start following the trajectory once it is published (see Part 3).\n\n<img width=\"1830\" height=\"1042\" alt=\"image\" src=\"https://github.com/user-attachments/assets/84eef922-1eb4-4218-aa6b-85777ffe9e77\" />\n\n## 3. Ego-Planner-ROS2\nPlease follow this repository to compile and run the planner: https://github.com/DongnanHu6556/ego-swarm-ros2/tree/main\n\nBefore the autonomous flight, please make sure the drone is hovering and in offboard mode. Then you can use \"2D Goal Pose\" to publish the target.\n\n<img width=\"1831\" height=\"958\" alt=\"image\" src=\"https://github.com/user-attachments/assets/ff61ae6c-3bfe-4e64-8892-5c4bb7227c41\" />\n\nThe simulation video: https://www.bilibili.com/video/BV1jkqBBfEaZ/?spm_id_from=333.1387.list.card_archive.click&vd_source=a64220b55ea13ec3a0ad1166c315e72f\n","encoding":"utf-8","sha":"2382094a02550c6a76a25ea6169466df12e00f07","display_url":"https://github.com/DongnanHu6556/ego-planner-ros2-sim/blob/main/README.md","display_title":"README.md"}

## Activity

    $ pwd; git status --short; rg --files -g 'AGENTS.md' -g 'README*' -g 'package.xml' -g '*.launch.py' -g '*.launch' -g '*.sh' -g '*.yaml' -g '!build/**' -g '!install/**' -g '!log/**'
    /home/li/sitl_proj/ego_ws
     M ../README.md
    ?? ../README_old.md
    ?? ./
    ?? ../gazebo_start/
    ?? ../my_record/
    src/ego-swarm-ros2/px4_launch/single.sh
    src/ego-swarm-ros2/px4_launch/multiple_3.sh
    src/ego-swarm-ros2/px4_launch/multiple_init.sh
    src/ego-swarm-ros2/px4_launch/README.md
    src/ego-swarm-ros2/planner/bspline_opt/package.xml
    src/ego-swarm-ros2/planner/traj_utils/package.xml
    src/ego-swarm-ros2/planner/path_searching/package.xml
    src/ego-swarm-ros2/planner/ego_planner/package.xml
    src/ego-swarm-ros2/planner/ego_planner/launch/single_run_in_sim.launch.py
    src/ego-swarm-ros2/planner/ego_planner/launch/simulator.launch.py
    src/ego-swarm-ros2/planner/ego_planner/launch/swarm_large.launch.py
    src/ego-swarm-ros2/planner/ego_planner/launch/run_in_sim.launch.py
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py
    src/ego-swarm-ros2/planner/ego_planner/launch/rviz.launch.py
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py
    src/ego-swarm-ros2/planner/ego_planner/launch/swarm.launch.py
    src/ego-swarm-ros2/planner/drone_detect/package.xml
    src/ego-swarm-ros2/px4_ego_agent/package.xml
    src/ego-swarm-ros2/planner/drone_detect/launch/drone_detect.launch.py
    src/ego-swarm-ros2/planner/drone_detect/launch/ros_package_template_overlying_params.launch.py
    src/ego-swarm-ros2/px4_ego_agent/launch/single.launch.py
    src/ego-swarm-ros2/planner/drone_detect/config/camera.yaml
    src/ego-swarm-ros2/planner/drone_detect/config/default.yaml
    src/ego-swarm-ros2/px4_ego_agent/README.md
    src/ego-swarm-ros2/planner/plan_env/package.xml
    src/ego-swarm-ros2/README.md
    src/ego-swarm-ros2/utils/odom_visualization/package.xml
    src/ego-swarm-ros2/utils/waypoint_generator/package.xml
    src/ego-swarm-ros2/utils/multi_map_server/package.xml
    src/ego-swarm-ros2/planner/drone_detect/README.md
    src/ego-swarm-ros2/uav_simulator/map_generator/package.xml
    src/ego-swarm-ros2/uav_simulator/so3_control/package.xml
    src/ego-swarm-ros2/utils/pose_utils/package.xml
    src/ego-swarm-ros2/uav_simulator/so3_control/config/corrections_hummingbird.yaml
    src/ego-swarm-ros2/uav_simulator/so3_control/config/gains_pelican.yaml
    src/ego-swarm-ros2/uav_simulator/so3_control/config/gains_hummingbird.yaml
    src/ego-swarm-ros2/uav_simulator/so3_control/config/corrections_pelican.yaml
    src/ego-swarm-ros2/uav_simulator/so3_control/config/gains.yaml
    src/ego-swarm-ros2/utils/cmake_utils/package.xml
    src/ego-swarm-ros2/utils/quadrotor_msgs/package.xml
    src/ego-swarm-ros2/uav_simulator/fake_drone/package.xml
    src/ego-swarm-ros2/utils/uav_utils/package.xml
    src/ego-swarm-ros2/uav_simulator/local_sensing/package.xml
    src/ego-swarm-ros2/uav_simulator/local_sensing/config/camera.yaml
    src/ego-swarm-ros2/uav_simulator/mockamap/package.xml
    src/ego-swarm-ros2/uav_simulator/so3_quadrotor_simulator/package.xml
    src/ego-swarm-ros2/uav_simulator/mockamap/launch/post2d.launch.py
    src/ego-swarm-ros2/uav_simulator/mockamap/launch/mockamap.launch.py
    src/ego-swarm-ros2/uav_simulator/mockamap/launch/maze3d.launch.py
    src/ego-swarm-ros2/uav_simulator/mockamap/launch/maze2d.launch.py
    src/ego-swarm-ros2/uav_simulator/mockamap/launch/perlin3d.launch.py
    src/ego-swarm-ros2/uav_simulator/so3_quadrotor_simulator/launch/simulator_example.launch.py
    src/ego-swarm-ros2/uav_simulator/so3_quadrotor_simulator/include/ode/README
    src/ego-swarm-ros2/utils/px4_msgs/package.xml
    src/ego-swarm-ros2/utils/px4_msgs/README.md
    ✓ • 0ms

## Activity

    $ for f in AGENTS.md ../AGENTS.md src/AGENTS.md src/ego-swarm-ros2/AGENTS.md; do if test -f "$f"; then cat "$f"; fi; done; ls -a ..; ls -a; rg --files src/ego-swarm-ros2/px4_ego_agent ../gazebo_start ../my_record; nl -ba ../README.md | head -240; git -C src/ego-swarm-ros2 remote -v
    .
    ..
    .git
    .gitignore
    .vscode
    README.md
    README.md~
    README_old.md
    ego_ws
    gazebo_start
    my_record
    sitl_docs
    .
    ..
    .vscode
    build
    install
    log
    src
    src/ego-swarm-ros2/px4_ego_agent/src/OffBoardControl.cpp
    src/ego-swarm-ros2/px4_ego_agent/src/PX4EgoAgent.cpp
    src/ego-swarm-ros2/px4_ego_agent/package.xml
    src/ego-swarm-ros2/px4_ego_agent/CMakeLists.txt
    src/ego-swarm-ros2/px4_ego_agent/README.md
    src/ego-swarm-ros2/px4_ego_agent/launch/single.launch.py
    ../my_record/ego_sitl_rviz_debug.md
    ../gazebo_start/simulation-gazebo
    ../gazebo_start/depth_gz_bridge.py
    src/ego-swarm-ros2/px4_ego_agent/include/px4_ego_agent/OffBoardControl.h
    src/ego-swarm-ros2/px4_ego_agent/include/px4_ego_agent/PX4EgoAgent.h
         1    # px4-sitl-gazebo-ego   2026.11.28
         2    主要问题
         3    （1）cv_bridge.h .hpp 使用问题
         4    (2) px4版本问题，px4_msg COLCON_IGNORE
         5    (3) 相机内外参问题 改了但似乎仿真还是不行，rviz显示错误，似乎是坐标对齐问题
         6    （4）增加一行参数，可以控制QGC的需要与否
         7
         8
         9    # px4-sitl-gazebo-ego
        10
        11    ## 0. Envirouments:
        12    - Ubuntu24.04
        13
        14    - ROS2 Jazzy
        15
        16    - PX4 Firmware (1.17.0,) and px4_msgs (v1.17) (please follow this guide: [PX4-ROS2-Guide](https://docs.px4.io/main/zh/ros2/user_guide))
        17
        18    - QGroundControl V5.0.8
        19
        20    - Gazebo Harmonic (gz-sim 8.10)
        21
        22    - Micro XRCE Agent
        23
        24    - Mavros2
    origin    https://github.com/DongnanHu6556/ego-swarm-ros2.git (fetch)
    origin    https://github.com/DongnanHu6556/ego-swarm-ros2.git (push)
    ✓ • 0ms

## Activity

    $ nl -ba ../my_record/ego_sitl_rviz_debug.md | head -250; nl -ba ../README_old.md | head -180; git -C src/ego-swarm-ros2 status --short; ls src -a; ls /home/li; ls -al ../sitl_docs
         1    # EGO SITL 地图与 2D Goal 排查记录
         2
         3    2026-11-20 · Ubuntu 24.04 / ROS 2 Jazzy / PX4 1.17 SITL / Gazebo Harmonic
         4
         5    ## 已定位的问题和处理
         6
         7    - **障碍物投影偏移。** 当前工作区 `~/sitl_proj/ego_ws` 的源码已使用 OAK-D Lite 内参，但 `ros2 launch` 读取的 `install` 副本还在用旧的 RealSense 参数。旧主点甚至超出了 320×240 深度图。单独重建 `ego_planner` 后，实测生效值为 `cx=159.5、cy=119.5、fx=fy=216.25`。
         8    - **目标超出地图边界。** 原默认地图为 10×10 m，X 范围约为 ±5 m。曾在 RViz 点到 `x=9.09 m`，EGO 的碰撞查询会把越界点当作占用。将 `single_uav_gazebo.launch.py` 的默认地图改为 40×30×4 m，并保留 XY 尺寸的命令行覆盖。
         9    - **地图空白。** 有一次 RViz 已打开，而 EGO 规划器未启动，`/drone_0_grid/grid_map/occupancy_inflate` 的发布者数量为 0。启动规划器后看 RViz 的 `map inflate`。本次排查未修改 RViz 配置。
        10    - **点 2D Goal 后飞机悬停。** RViz 已发出 `/goal_pose`，但控制脚本日志只收到 `t`，仍在发布起飞驻留指令。悬停后在 `mode_key.py` 输入 `o`，再用 RViz 点附近的空旷目标。闭环复测中，`t` 下 EGO 已发布轨迹、飞机仍悬停，切到 `o` 后成功跟踪约 1 m 外的目标，水平误差降到约 0.21 m。
        11
        12    ## 构建与核对
        13
        14    在新终端使用当前工作区 `~/sitl_proj/ego_ws`。
        15
        16    ```bash
        17    cd ~/sitl_proj/ego_ws
        18    source /opt/ros/jazzy/setup.bash
        19    colcon build --packages-select ego_planner
        20    source install/setup.bash
        21    ros2 pkg prefix ego_planner
        22    ros2 launch ego_planner single_uav_gazebo.launch.py
        23    ```
        24
        25    在另一个加载了同一工作区的终端检查运行状态。
        26
        27    ```bash
        28    ros2 param dump /drone_0_ego_planner_node | grep -E 'grid_map/(map_size_[xyz]|[cf][xy])'
        29    ros2 topic info /drone_0_grid/grid_map/occupancy_inflate
        30    ros2 topic hz /drone_0_planning/pos_cmd
        31    ```
        32
        33    ## 查看地图时的差异
        34
        35    Gazebo 场景已恢复原仓库布局，本地 SDF 仍有一根柱子的初始 Y 坐标相差 0.20 m。对照时在 RViz 用俯视查看 `map inflate`，它显示相机观测到的局部膨胀占据点云。实测 Gazebo 出生点 `(-6, 0)` 对应 MAVROS 局部坐标约 `(0, 0)`，本次轴向一致，可用 `RViz X ≈ Gazebo X + 6 m` 找同一根柱子。
        36
        37    已验证固定机位下点云能分辨出独立障碍区域，以及短程目标的闭环跟踪。飞行转向后是否会出现障碍物重影仍待验证，如有重影，优先排查深度图与里程计的时间同步和相机安装外参。
         1    # ego-planner-ros2-sim
         2    Description of ego planner ros2 simulation in gazebo
         3
         4    ## 0. Precondition:
         5
         6    - Ubuntu22.04
         7
         8    - ROS2 Humble
         9
        10    - PX4 Firmware (>= 1.14.0,) and px4_msgs (please follow this guide: [PX4-ROS2-Guide](https://docs.px4.io/main/zh/ros2/user_guide))
        11
        12    - QGroundControl
        13
        14    - Gazebo Harmonic (Tips: use `sudo apt-get install ros-humble-ros-gzharmonic`. The command `sudo apt-get install gz-harmonic` may lead to problems of gz_bridge at following steps)
        15
        16    - Micro XRCE Agent
        17
        18    - Mavros2
        19
        20    ## 1. PX4 Gazebo Simulation Setup
        21
        22    ### 1.1 PX4 Simulation Launch File Location
        23    ```
        24    git clone https://github.com/DongnanHu6556/ego-planner-ros2-sim.git
        25    cd ./ego-planner-ros2-sim
        26    cp px4_sitl_ros2.launch.py <your_px4_path>/PX4-Autopilot/launch
        27    ```
        28
        29    ### 1.2 Gazebo Related Script Location
        30    ```
        31    mkdir -p ~/ros_proj/gazebo_start
        32    cp simulation-gazebo depth_gz_bridge.py ~/ros_proj/gazebo_start
        33    # This command is used to download worlds and models in .simulation-gazebo
        34    cd ~/ros_proj/gazebo_start && python3 simulation-gazebo
        35    # Then you can put your world and models in .simulation-gazebo. Here I provide my world file ego.sdf
        36    cd ~/ego-planner-ros2-sim
        37    cp ego.sdf ~/.simulation-gazebo/worlds
        38    ```
        39    Then change `simulation-gazebo` file:
        40
        41    In line 18 `parser.add_argument('--world', help='World to run in Gazebo', required=False, default="default")`, change the world name form `"default"` to `"ego"`
        42
        43    ### 1.3 Launch PX4 Gazebo Simulation
        44    ```
        45    # Please notice your launch path
        46    ros2 launch ./PX4-Autopilot/launch/px4_sitl_ros2.launch.py
        47    ```
        48    Then you can see the interface:
        49    <img width="1827" height="1039" alt="ego-sim-screenshot" src="https://github.com/user-attachments/assets/7c34ff3f-3833-4d82-8ea5-47a7cb982e16" />
        50
        51    ## 2. PX4 Control Fsm
        52    This package is designed to send the Ego Planner’s trajectory to the PX4 low-level controller, while also providing state management. The topics are transmitted via the Micro XRCE Agent.
        53    Please follow this link to install the package: https://github.com/DongnanHu6556/px4_ego/tree/main
        54    ```
        55    ros2 run px4_ego_py offboard_control_test
        56    cd px4_ego
        57    python3 mode_key.py
        58    ```
        59    - Firstly, input 't' in keyboard terminal to make the drone takeoff.
        60    - Secoundly, when hovering at the desire height, inputting 'o' to switch the drone to Offboard mode.
        61    - Then, the drone will start following the trajectory once it is published (see Part 3).
        62
        63    <img width="1830" height="1042" alt="image" src="https://github.com/user-attachments/assets/84eef922-1eb4-4218-aa6b-85777ffe9e77" />
        64
        65    ## 3. Ego-Planner-ROS2
        66    Please follow this repository to compile and run the planner: https://github.com/DongnanHu6556/ego-swarm-ros2/tree/main
        67
        68    Before the autonomous flight, please make sure the drone is hovering and in offboard mode. Then you can use "2D Goal Pose" to publish the target.
        69
        70    <img width="1831" height="958" alt="image" src="https://github.com/user-attachments/assets/ff61ae6c-3bfe-4e64-8892-5c4bb7227c41" />
        71
        72    The simulation video: https://www.bilibili.com/video/BV1jkqBBfEaZ/?spm_id_from=333.1387.list.card_archive.click&vd_source=a64220b55ea13ec3a0ad1166c315e72f
     M planner/drone_detect/include/drone_detect/drone_detector.h
     M planner/ego_planner/launch/advanced_param.launch.py
     M planner/ego_planner/launch/single_uav_gazebo.launch.py
     M planner/plan_env/include/plan_env/grid_map.h
    .
    ..
    ego-swarm-ros2
    Micro-XRCE-DDS-Agent
    Miniconda3-latest-Linux-x86_64.sh
    PX4-Autopilot
    Ubuntu重装前环境与备份清单.md
    gcopter_ws
    kr_map_ws
    learning_ros2
    miniconda3
    px4_ego
    ros2_humble_docker (备份)
    ros2_px4_ws
    sitl_proj
    snap
    sys_reload
    sys_reload-github
    下载
    公共
    图片
    文档
    桌面
    模板
    视频
    音乐
    total 16
    drwxrwxr-x 4 li li 4096 Nov 19 16:24 .
    drwxrwxr-x 8 li li 4096 Dec 14 18:53 ..
    drwxrwxr-x 2 li li 4096 Nov 19 22:35 .vscode
    drwxrwxr-x 3 li li 4096 Nov 19 19:57 ego-planner-ros2-sim
    ✓ • 0ms

## Activity

    $ rg --files /home/li/px4_ego /home/li/PX4-Autopilot/launch -g '*.py' -g AGENTS.md; rg -n 'Node\(|remappings|odom|depth|pose|cx|cy|fx|fy|flight_type|map_size|bspline|position_cmd' src/ego-swarm-ros2/planner/ego_planner/launch/{single_uav_gazebo,advanced_param}.launch.py; nl -ba ../gazebo_start/depth_gz_bridge.py | head -200; rg -n 'enum|State|subscribe|publisher|create_wall_timer' src/ego-swarm-ros2/px4_ego_agent/{src,include}
    /home/li/px4_ego/mode_key.py
    /home/li/px4_ego/src/px4_ego_bringup/setup.py
    /home/li/px4_ego/src/px4_ego_bringup/px4_ego_bringup/mode_key.py
    /home/li/px4_ego/src/px4_ego_bringup/px4_ego_bringup/__init__.py
    /home/li/px4_ego/src/px4_ego_bringup/launch/offboard_with_keyboard.launch.py
    /home/li/px4_ego/src/px4_auto_takeoff_offboard/setup.py
    /home/li/px4_ego/src/px4_auto_takeoff_offboard/launch/auto_takeoff_offboard.launch.py
    /home/li/px4_ego/src/px4_auto_takeoff_offboard/px4_auto_takeoff_offboard/auto_takeoff_offboard.py
    /home/li/px4_ego/src/px4_auto_takeoff_offboard/px4_auto_takeoff_offboard/__init__.py
    /home/li/px4_ego/src/build/px4_ego_bringup/prefix_override/sitecustomize.py
    /home/li/px4_ego/src/build/px4_ego_bringup/build/lib/px4_ego_bringup/mode_key.py
    /home/li/px4_ego/src/build/px4_ego_bringup/build/lib/px4_ego_bringup/__init__.py
    /home/li/px4_ego/src/build/px4_auto_takeoff_offboard/prefix_override/sitecustomize.py
    /home/li/px4_ego/src/build/px4_auto_takeoff_offboard/build/lib/px4_auto_takeoff_offboard/auto_takeoff_offboard.py
    /home/li/px4_ego/src/build/px4_auto_takeoff_offboard/build/lib/px4_auto_takeoff_offboard/__init__.py
    /home/li/px4_ego/src/px4_ego_py/setup.py
    /home/li/px4_ego/src/px4_ego_py/test/test_pep257.py
    /home/li/px4_ego/src/px4_ego_py/test/test_flake8.py
    /home/li/px4_ego/src/px4_ego_py/test/test_copyright.py
    /home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py
    /home/li/px4_ego/src/px4_ego_py/px4_ego_py/__init__.py
    /home/li/px4_ego/src/install/_local_setup_util_ps1.py
    /home/li/px4_ego/src/build/px4_ego_py/prefix_override/sitecustomize.py
    /home/li/px4_ego/src/install/px4_ego_bringup/lib/python3.12/site-packages/px4_ego_bringup/mode_key.py
    /home/li/px4_ego/src/install/px4_ego_bringup/lib/python3.12/site-packages/px4_ego_bringup/__init__.py
    /home/li/px4_ego/src/install/px4_auto_takeoff_offboard/lib/python3.12/site-packages/px4_auto_takeoff_offboard/auto_takeoff_offboard.py
    /home/li/px4_ego/src/install/px4_auto_takeoff_offboard/lib/python3.12/site-packages/px4_auto_takeoff_offboard/__init__.py
    /home/li/px4_ego/src/build/px4_ego_py/build/lib/px4_ego_py/offboard_control_test.py
    /home/li/px4_ego/src/build/px4_ego_py/build/lib/px4_ego_py/__init__.py
    /home/li/px4_ego/src/install/_local_setup_util_sh.py
    /home/li/px4_ego/src/install/px4_ego_bringup/share/px4_ego_bringup/launch/offboard_with_keyboard.launch.py
    /home/li/px4_ego/src/install/px4_auto_takeoff_offboard/share/px4_auto_takeoff_offboard/launch/auto_takeoff_offboard.launch.py
    /home/li/px4_ego/src/install/px4_ego_py/lib/python3.12/site-packages/px4_ego_py/offboard_control_test.py
    /home/li/px4_ego/src/install/px4_ego_py/lib/python3.12/site-packages/px4_ego_py/__init__.py
    /home/li/PX4-Autopilot/launch/px4_sitl_ros2.launch.py
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:9:    map_size_x = LaunchConfiguration('map_size_x_', default=60.0)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:10:    map_size_y = LaunchConfiguration('map_size_y_', default=50.0)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:11:    map_size_z = LaunchConfiguration('map_size_z_', default=5.0)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:13:    odometry_topic = LaunchConfiguration('odometry_topic', default='odom')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:14:    camera_pose_topic = LaunchConfiguration('camera_pose_topic', default='camera_pose')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:15:    depth_topic = LaunchConfiguration('depth_topic', default='depth_image')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:19:    # cx = LaunchConfiguration('cx', default=321.04638671875)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:20:    # cy = LaunchConfiguration('cy', default=243.44969177246094)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:21:    # fx = LaunchConfiguration('fx', default=387.229248046875)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:22:    # fy = LaunchConfiguration('fy', default=387.229248046875)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:25:    cx = LaunchConfiguration('cx', default=159.5)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:26:    cy = LaunchConfiguration('cy', default=119.5)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:27:    fx = LaunchConfiguration('fx', default=216.25)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:28:    fy = LaunchConfiguration('fy', default=216.25)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:51:    flight_type = LaunchConfiguration('flight_type', default=2)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:59:    map_size_x_arg = DeclareLaunchArgument('map_size_x_', default_value=map_size_x, description='Map size along X')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:60:    map_size_y_arg = DeclareLaunchArgument('map_size_y_', default_value=map_size_y, description='Map size along Y')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:61:    map_size_z_arg = DeclareLaunchArgument('map_size_z_', default_value=map_size_z, description='Map size along Z')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:62:    odometry_topic_arg = DeclareLaunchArgument('odometry_topic', default_value=odometry_topic, description='Odometry topic')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:63:    camera_pose_topic_arg = DeclareLaunchArgument('camera_pose_topic', default_value=camera_pose_topic, description='Camera pose topic')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:64:    depth_topic_arg = DeclareLaunchArgument('depth_topic', default_value=depth_topic, description='Depth topic')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:66:    cx_arg = DeclareLaunchArgument('cx', default_value=cx, description='Camera intrinsic cx')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:67:    cy_arg = DeclareLaunchArgument('cy', default_value=cy, description='Camera intrinsic cy')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:68:    fx_arg = DeclareLaunchArgument('fx', default_value=fx, description='Camera intrinsic fx')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:69:    fy_arg = DeclareLaunchArgument('fy', default_value=fy, description='Camera intrinsic fy')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:91:    flight_type_arg = DeclareLaunchArgument('flight_type', default_value=flight_type, description='flight_type')
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:97:    ego_planner_node = Node(
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:102:        remappings=[
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:103:            # ('odom_world', ['drone_', drone_id, '_', odometry_topic]),
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:104:            ('odom_world', [odometry_topic]),
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:105:            ('planning/bspline', ['drone_', drone_id, '_planning/bspline']),
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:107:            ('planning/broadcast_bspline_from_planner', '/broadcast_bspline'),
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:108:            ('planning/broadcast_bspline_to_planner', '/broadcast_bspline'),
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:116:            # ('grid_map/odom', ['drone_', drone_id, '_', odometry_topic]),
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:117:            ('grid_map/odom', [odometry_topic]),
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:120:            ('grid_map/pose', ['drone_', drone_id, '_', camera_pose_topic]),
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:121:            # ('grid_map/depth', ['drone_', drone_id, '_', depth_topic]),
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:122:            ('grid_map/depth', [depth_topic]),
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:123:            ('grid_map/occupancy_inflate', ['drone_', drone_id, '_grid/grid_map/occupancy_inflate'])
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:124:            # ('/move_base_simple/goal', ['/goal_pose'])
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:127:            {'fsm/flight_type': flight_type},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:132:            {'fsm/emergency_time': 1.0},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:154:            {'grid_map/map_size_x': map_size_x},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:155:            {'grid_map/map_size_y': map_size_y},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:156:            {'grid_map/map_size_z': map_size_z},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:164:            {'grid_map/cx': cx},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:165:            {'grid_map/cy': cy},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:166:            {'grid_map/fx': fx},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:167:            {'grid_map/fy': fy},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:168:            # depth filter
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:169:            {'grid_map/use_depth_filter': True},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:170:            {'grid_map/depth_filter_tolerance': 0.15},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:171:            {'grid_map/depth_filter_maxdist': 5.0},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:172:            {'grid_map/depth_filter_mindist': 0.2},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:173:            {'grid_map/depth_filter_margin': 2},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:174:            {'grid_map/k_depth_scaling_factor': 1000.0},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:188:            {'grid_map/pose_type': 2},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:210:            {'bspline/limit_vel': max_vel},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:211:            {'bspline/limit_acc': max_acc},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:212:            {'bspline/limit_ratio': 1.1},
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:225:    ld.add_action(map_size_x_arg)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:226:    ld.add_action(map_size_y_arg)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:227:    ld.add_action(map_size_z_arg)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:228:    ld.add_action(odometry_topic_arg)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:229:    ld.add_action(camera_pose_topic_arg)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:230:    ld.add_action(depth_topic_arg)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:232:    ld.add_action(cx_arg)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:233:    ld.add_action(cy_arg)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:234:    ld.add_action(fx_arg)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:235:    ld.add_action(fy_arg)
    src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py:257:    ld.add_action(flight_type_arg)
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:16:    map_size_x = LaunchConfiguration('map_size_x')
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:17:    map_size_y = LaunchConfiguration('map_size_y')
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:18:    map_size_z = LaunchConfiguration('map_size_z', default=4.0)
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:26:    odom_topic = LaunchConfiguration('odom_topic', default='/mavros/local_position/odom')
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:27:    depth_topic = LaunchConfiguration('depth_topic', default='/depth_camera_bestef')
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:29:    # goal_pose = LaunchConfiguration('goal_pose', default='/goal_pose')
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:32:    map_size_x_cmd = DeclareLaunchArgument('map_size_x', default_value='40.0', description='Map size along x')
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:33:    map_size_y_cmd = DeclareLaunchArgument('map_size_y', default_value='30.0', description='Map size along y')
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:34:    map_size_z_cmd = DeclareLaunchArgument('map_size_z', default_value=map_size_z, description='Map size along z')
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:42:    odom_topic_cmd = DeclareLaunchArgument('odom_topic', default_value=odom_topic, description='Odometry topic')
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:43:    depth_topic_cmd = DeclareLaunchArgument('depth_topic', default_value=depth_topic, description='Depth Camera topic')
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:49:    world2map_static_tf = Node(
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:61:    odom2baselink_static_tf = Node(
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:64:        name="odom_to_base_broadcaster",
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:69:            "odom", "base_link"
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:79:            'map_size_x_': map_size_x,
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:80:            'map_size_y_': map_size_y,
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:81:            'map_size_z_': map_size_z,
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:82:            'odometry_topic': odom_topic,
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:83:            'depth_topic': depth_topic,
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:90:            'flight_type': str(1),
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:115:    traj_server_node = Node(
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:120:        remappings=[
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:121:            ('position_cmd', ['drone_', drone_id, '_planning/pos_cmd']),
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:122:            ('planning/bspline', ['drone_', drone_id, '_planning/bspline'])
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:131:    ld.add_action(map_size_x_cmd)
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:132:    ld.add_action(map_size_y_cmd)
    src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py:135:    ld.add_action(odom2baselink_static_tf)
         1    #!/usr/bin/env python3
         2    import rclpy
         3    from rclpy.node import Node
         4    from sensor_msgs.msg import Image
         5    from cv_bridge import CvBridge
         6    import cv2
         7    import numpy as np
         8    from std_msgs.msg import Header
         9    from rclpy.qos import qos_profile_sensor_data
        10
        11    class DepthPublisher(Node):
        12        def __init__(self):
        13            super().__init__('depth_img_transfer')
        14            self.subscription = self.create_subscription(
        15                Image,
        16                '/depth_camera',
        17                self.depth_callback,
        18                10
        19            )
        20            self.publisher = self.create_publisher(
        21                Image,
        22                '/depth_camera_bestef',
        23                qos_profile_sensor_data
        24            )
        25            self.bridge = CvBridge()
        26            self.background_depth = 10.0
        27            self.saved = False
        28
        29        def depth_callback(self, msg):
        30            height = int(msg.height)
        31            width = int(msg.width)
        32            depth_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='passthrough')
        33            depth_data = msg.data
        34            depth_array = np.frombuffer(depth_data, dtype=np.float32).reshape((height, width))
        35            depth_msg = self.bridge.cv2_to_imgmsg(depth_array, encoding="32FC1")
        36            depth_msg.header = Header()
        37            depth_msg.header.stamp = self.get_clock().now().to_msg()
        38            depth_msg.header.frame_id = "odom"
        39            self.publisher.publish(depth_msg)
        40            # if not self.saved:
        41            #     print(depth_msg.data)
        42            #     self.saved = True
        43
        44    def main(args=None):
        45        rclpy.init(args=args)
        46        node = DepthPublisher()
        47        rclpy.spin(node)
        48        node.destroy_node()
        49        rclpy.shutdown()
        50
        51    if __name__ == '__main__':
        52        main()
    src/ego-swarm-ros2/px4_ego_agent/include/px4_ego_agent/OffBoardControl.h:34:    rclcpp::Publisher<px4_msgs::msg::OffboardControlMode>::SharedPtr offboard_control_mode_publisher_;
    src/ego-swarm-ros2/px4_ego_agent/include/px4_ego_agent/OffBoardControl.h:35:    rclcpp::Publisher<px4_msgs::msg::TrajectorySetpoint>::SharedPtr trajectory_setpoint_publisher_;
    src/ego-swarm-ros2/px4_ego_agent/include/px4_ego_agent/OffBoardControl.h:36:    rclcpp::Publisher<px4_msgs::msg::VehicleCommand>::SharedPtr vehicle_command_publisher_;
    src/ego-swarm-ros2/px4_ego_agent/src/OffBoardControl.cpp:22:    offboard_control_mode_publisher_ = node_->create_publisher<OffboardControlMode>(
    src/ego-swarm-ros2/px4_ego_agent/src/OffBoardControl.cpp:24:    trajectory_setpoint_publisher_ = node_->create_publisher<TrajectorySetpoint>("fmu/in/trajectory_setpoint", 10);
    src/ego-swarm-ros2/px4_ego_agent/src/OffBoardControl.cpp:25:    vehicle_command_publisher_ = node_->create_publisher<VehicleCommand>("fmu/in/vehicle_command", 10);
    src/ego-swarm-ros2/px4_ego_agent/src/OffBoardControl.cpp:33:        trajectory_setpoint_publisher_->publish(target_);
    src/ego-swarm-ros2/px4_ego_agent/src/OffBoardControl.cpp:35:    timer_ = node_->create_wall_timer(100ms, timer_callback);
    src/ego-swarm-ros2/px4_ego_agent/src/OffBoardControl.cpp:89:    offboard_control_mode_publisher_->publish(msg);
    src/ego-swarm-ros2/px4_ego_agent/src/OffBoardControl.cpp:103:    trajectory_setpoint_publisher_->publish(msg);
    src/ego-swarm-ros2/px4_ego_agent/src/OffBoardControl.cpp:124:    vehicle_command_publisher_->publish(msg);
    ✓ • 0ms

## Activity

    $ nl -ba /home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py | head -390; nl -ba /home/li/PX4-Autopilot/launch/px4_sitl_ros2.launch.py | head -260; nl -ba /home/li/px4_ego/src/px4_ego_bringup/launch/offboard_with_keyboard.launch.py | head -140; rg -n 'create_subscription|create_publisher|case |goal_pose|end_pt_|traj_id|create_wall_timer|depthOdomCallback|cam2body' src/ego-swarm-ros2/{planner/ego_planner/src/{ego_replan_fsm,traj_server}.cpp,planner/plan_env/src/grid_map.cpp}
         1    #!/usr/bin/env python3
         2    ############################################################################
         3    #
         4    #   Copyright (C) 2022 PX4 Development Team. All rights reserved.
         5    #
         6    # Redistribution and use in source and binary forms, with or without
         7    # modification, are permitted provided that the following conditions
         8    # are met:
         9    #
        10    # 1. Redistributions of source code must retain the above copyright
        11    #    notice, this list of conditions and the following disclaimer.
        12    # 2. Redistributions in binary form must reproduce the above copyright
        13    #    notice, this list of conditions and the following disclaimer in
        14    #    the documentation and/or other materials provided with the
        15    #    distribution.
        16    # 3. Neither the name PX4 nor the names of its contributors may be
        17    #    used to endorse or promote products derived from this software
        18    #    without specific prior written permission.
        19    #
        20    # THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
        21    # "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
        22    # LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS
        23    # FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE
        24    # COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT,
        25    # INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING,
        26    # BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS
        27    # OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED
        28    # AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
        29    # LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN
        30    # ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
        31    # POSSIBILITY OF SUCH DAMAGE.
        32    #
        33    ############################################################################
        34
        35    import rclpy
        36    import numpy as np
        37    from rclpy.node import Node
        38    from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSHistoryPolicy, QoSDurabilityPolicy
        39    from px4_msgs.msg import OffboardControlMode, TrajectorySetpoint, VehicleStatus, VehicleLocalPosition, VehicleCommand, VehicleOdometry
        40    from quadrotor_msgs.msg import PositionCommand
        41    from std_msgs.msg import String
        42    import math
        43
        44
        45    class OffboardControl(Node):
        46
        47        def __init__(self):
        48            super().__init__('ego_pos_command_publisher')
        49
        50            # QoS profiles
        51            qos_profile_pub = QoSProfile(
        52                reliability=QoSReliabilityPolicy.BEST_EFFORT,
        53                durability=QoSDurabilityPolicy.TRANSIENT_LOCAL,
        54                history=QoSHistoryPolicy.KEEP_LAST,
        55                depth=0
        56            )
        57            qos_profile_sub = QoSProfile(
        58                reliability=QoSReliabilityPolicy.BEST_EFFORT,
        59                durability=QoSDurabilityPolicy.VOLATILE,
        60                history=QoSHistoryPolicy.KEEP_LAST,
        61                depth=0
        62            )
        63
        64            self.status_sub = self.create_subscription(
        65                VehicleStatus,
        66                'fmu/out/vehicle_status',
        67                self.vehicle_status_callback,
        68                qos_profile_sub)
        69            self.status_sub = self.create_subscription(
        70                VehicleStatus,
        71                'fmu/out/vehicle_status_v1',
        72                self.vehicle_status_callback,
        73                qos_profile_sub)
        74            self.vehicle_local_position_sub = self.create_subscription(
        75                VehicleLocalPosition, '/fmu/out/vehicle_local_position_v1', self.vehicle_local_position_callback, qos_profile_sub)
        76            self.vehicle_visual_odom_sub = self.create_subscription(
        77                VehicleOdometry, '/fmu/in/vehicle_visual_odometry', self.vehicle_visual_odom_callback, qos_profile_sub)
        78            self.planning_pos_cmd_sub = self.create_subscription(
        79                PositionCommand,'/drone_0_planning/pos_cmd', self.planning_pos_cmd_callback, qos_profile_sub)
        80            self.mode_cmd_sub = self.create_subscription(
        81                String, '/mode_key', self.mode_cmd_callback, qos_profile_sub)
        82
        83            self.publisher_offboard_mode = self.create_publisher(OffboardControlMode, 'fmu/in/offboard_control_mode', qos_profile_pub)
        84            self.publisher_trajectory = self.create_publisher(TrajectorySetpoint, 'fmu/in/trajectory_setpoint', qos_profile_pub)
        85            self.publisher_vehicle_command = self.create_publisher(VehicleCommand, '/fmu/in/vehicle_command', qos_profile_pub)
        86
        87            self.control_mode = 'm'
        88
        89            self.offboard_setpoint_counter = 0
        90            self.land_trigger_counter = 0
        91            self.vehicle_local_position = VehicleLocalPosition()
        92            self.vehicle_visual_odom = VehicleOdometry()
        93            self.vehicle_status = VehicleStatus()
        94
        95            timer_period = 0.02  # seconds
        96            self.timer = self.create_timer(timer_period, self.cmdloop_callback)
        97            self.dt = timer_period
        98            self.nav_state = VehicleStatus.NAVIGATION_STATE_MAX
        99            self.arming_state = VehicleStatus.ARMING_STATE_DISARMED
       100            self.vehicle_local_position_received = False
       101            self.vehicle_visual_odom_received = False
       102            self.planning_pos_command_received = False
       103            self.takeoff_hover_des_set = False
       104            self.offboard_hover_des_set = False
       105            self.hover_setpoint = TrajectorySetpoint()
       106            # Note: no parameter callbacks are used to prevent sudden inflight changes of radii and omega
       107            # which would result in large discontinuities in setpoints
       108            self.theta = 0.0
       109            self.latest_planning_msg = None
       110            self.ros_to_fmu = np.array([
       111                [0, 1, 0],
       112                [1, 0, 0],
       113                [0, 0, -1]
       114            ])
       115        def quaternion_to_yaw(self, w, x, y, z):
       116            # yaw (Z axis rotation)
       117            siny_cosp = 2 * (w * z + x * y)
       118            cosy_cosp = 1 - 2 * (y * y + z * z)
       119            return math.atan2(siny_cosp, cosy_cosp)
       120
       121        def vehicle_status_callback(self, msg):
       122            # TODO: handle NED->ENU transformation
       123            # print("NAV_STATUS: ", msg.nav_state)
       124            # print("  - offboard status: ", VehicleStatus.NAVIGATION_STATE_OFFBOARD)
       125            self.nav_state = msg.nav_state
       126            self.arming_state = msg.arming_state
       127            self.vehicle_status = msg
       128
       129        def vehicle_visual_odom_callback(self, msg):
       130            self.vehicle_visual_odom = msg
       131            self.vehicle_visual_odom_received = True
       132
       133        def planning_pos_cmd_callback(self, msg):
       134            self.latest_planning_msg = msg
       135            self.planning_pos_command_received = True
       136
       137        def vehicle_local_position_callback(self, vehicle_local_position):
       138            """Callback function for vehicle_local_position topic subscriber."""
       139            self.vehicle_local_position = vehicle_local_position
       140            self.vehicle_local_position_received = True
       141
       142        def mode_cmd_callback(self, msg):
       143            self.control_mode = msg.data
       144
       145        def publish_offboard_control_heartbeat_signal(self):
       146            """Publish the offboard control mode."""
       147            msg = OffboardControlMode()
       148            msg.position = True
       149            msg.velocity = False
       150            msg.acceleration = False
       151            msg.attitude = False
       152            msg.body_rate = False
       153            msg.timestamp = int(self.get_clock().now().nanoseconds / 1000)
       154            self.publisher_offboard_mode.publish(msg)
       155
       156        def engage_offboard_mode(self):
       157            """Switch to offboard mode."""
       158            self.publish_vehicle_command(
       159                VehicleCommand.VEHICLE_CMD_DO_SET_MODE, param1=1.0, param2=6.0)
       160            self.get_logger().info("Switching to offboard mode")
       161
       162        def enter_position_mode(self):
       163            """Exit offboard mode and switch to position mode."""
       164            self.publish_vehicle_command(
       165                VehicleCommand.VEHICLE_CMD_DO_SET_MODE,
       166                param1=1.0,   # 1 = custom mode
       167                param2=4.0    # 4 = POSITION mode
       168            )
       169            self.get_logger().info("Exiting OFFBOARD mode → Switching to POSITION mode")
       170
       171        def arm(self):
       172            """Send an arm command to the vehicle."""
       173            self.publish_vehicle_command(
       174                VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM, param1=1.0)
       175            self.get_logger().info('Arm command sent')
       176
       177        def takeoff(self):
       178            """Takeoff to a specified altitude (default 1m)."""
       179            self.publish_vehicle_command(VehicleCommand.VEHICLE_CMD_NAV_TAKEOFF, param7=-1.0)
       180            self.get_logger().info(f"Taking off to 1.0 meters")
       181
       182        def land(self):
       183            """Switch to land mode."""
       184            self.publish_vehicle_command(VehicleCommand.VEHICLE_CMD_NAV_LAND)
       185            self.get_logger().info("Switching to land mode")
       186
       187        def disarm(self):
       188            """Send a disarm command to the vehicle."""
       189            self.publish_vehicle_command(
       190                VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM, param1=0.0)
       191            self.get_logger().info('Disarm command sent')
       192
       193        def publish_vehicle_command(self, command, **params) -> None:
       194            """Publish a vehicle command."""
       195            msg = VehicleCommand()
       196            msg.command = command
       197            msg.param1 = params.get("param1", 0.0)
       198            msg.param2 = params.get("param2", 0.0)
       199            msg.param3 = params.get("param3", 0.0)
       200            msg.param4 = params.get("param4", 0.0)
       201            msg.param5 = params.get("param5", 0.0)
       202            msg.param6 = params.get("param6", 0.0)
       203            msg.param7 = params.get("param7", 0.0)
       204            msg.target_system = 1
       205            msg.target_component = 1
       206            msg.source_system = 1
       207            msg.source_component = 1
       208            msg.from_external = True
       209            msg.timestamp = int(self.get_clock().now().nanoseconds / 1000)
       210            self.publisher_vehicle_command.publish(msg)
       211
       212        def position_msg_pub(self):
       213            msg = TrajectorySetpoint()
       214            if (self.vehicle_local_position_received and not self.vehicle_visual_odom_received):
       215                if not self.takeoff_hover_des_set:
       216                    self.hover_setpoint.position[0] = self.vehicle_local_position.x
       217                    self.hover_setpoint.position[1] = self.vehicle_local_position.y
       218                    self.hover_setpoint.position[2] = -0.9
       219                    self.hover_setpoint.yaw = self.vehicle_local_position.heading
       220                    self.takeoff_hover_des_set = True
       221                if self.takeoff_hover_des_set:
       222                    msg.position = self.hover_setpoint.position
       223                    msg.yaw = self.hover_setpoint.yaw
       224            elif (self.vehicle_visual_odom_received):
       225                if not self.takeoff_hover_des_set:
       226                    self.hover_setpoint.position[0] = self.vehicle_visual_odom.position[0]
       227                    self.hover_setpoint.position[1] = self.vehicle_visual_odom.position[1]
       228                    self.hover_setpoint.position[2] = -0.9
       229                    q_att = self.vehicle_visual_odom.q
       230                    self.hover_setpoint.yaw = self.quaternion_to_yaw(q_att[0],q_att[1],q_att[2],q_att[3])
       231                    self.takeoff_hover_des_set = True
       232                if self.takeoff_hover_des_set:
       233                    msg.position = self.hover_setpoint.position
       234                    msg.yaw = self.hover_setpoint.yaw
       235            msg.timestamp = int(self.get_clock().now().nanoseconds / 1000)
       236            self.publisher_trajectory.publish(msg)
       237
       238        # VehicleLocalPosition /fmu/out/vehicle_local_position_v1 for simulation
       239        # VehicleOdometry /fmu/in/vehicle_visual_odometry for real experiment
       240        def hover_cmd_pub(self):
       241            msg = TrajectorySetpoint()
       242            if (self.vehicle_local_position_received and not self.vehicle_visual_odom_received):
       243                if not self.offboard_hover_des_set:
       244                    self.hover_setpoint.position[0] = self.vehicle_local_position.x
       245                    self.hover_setpoint.position[1] = self.vehicle_local_position.y
       246                    self.hover_setpoint.position[2] = self.vehicle_local_position.z
       247                    self.hover_setpoint.yaw = self.vehicle_local_position.heading
       248                    self.offboard_hover_des_set = True
       249                if self.offboard_hover_des_set:
       250                    msg.position = self.hover_setpoint.position
       251                    msg.yaw = self.hover_setpoint.yaw
       252            elif (self.vehicle_visual_odom_received):
       253                if not self.offboard_hover_des_set:
       254                    self.hover_setpoint.position[0] = self.vehicle_visual_odom.position[0]
       255                    self.hover_setpoint.position[1] = self.vehicle_visual_odom.position[1]
       256                    self.hover_setpoint.position[2] = self.vehicle_visual_odom.position[2]
       257                    q_att = self.vehicle_visual_odom.q
       258                    self.hover_setpoint.yaw = self.quaternion_to_yaw(q_att[0],q_att[1],q_att[2],q_att[3])
       259                    self.offboard_hover_des_set = True
       260                if self.offboard_hover_des_set:
       261                    msg.position = self.hover_setpoint.position
       262                    msg.yaw = self.hover_setpoint.yaw
       263            msg.timestamp = int(self.get_clock().now().nanoseconds / 1000)
       264            self.publisher_trajectory.publish(msg)
       265
       266        def ego_cmd_pub(self):
       267            msg = TrajectorySetpoint()
       268            msg.timestamp = int(self.get_clock().now().nanoseconds / 1000)
       269            planning_position = np.array([self.latest_planning_msg.position.x,
       270                                        self.latest_planning_msg.position.y,
       271                                        self.latest_planning_msg.position.z])
       272            planning_velocity = np.array([self.latest_planning_msg.velocity.x,
       273                                        self.latest_planning_msg.velocity.y,
       274                                        self.latest_planning_msg.velocity.z])
       275            inv_ros_to_fmu = np.linalg.inv(self.ros_to_fmu)
       276            planning_position = inv_ros_to_fmu @ planning_position
       277            planning_velocity = inv_ros_to_fmu @ planning_velocity
       278            msg.position[0] = planning_position[0]
       279            msg.position[1] = planning_position[1]
       280            msg.position[2] = planning_position[2]
       281            msg.velocity[0] = planning_velocity[0]
       282            msg.velocity[1] = planning_velocity[1]
       283            msg.velocity[2] = planning_velocity[2]
       284            yaw_enu = self.latest_planning_msg.yaw
       285            msg.yaw = np.arctan2(np.cos(yaw_enu),np.sin(yaw_enu))
       286            # msg.yaw = np.arccos(np.sin(self.latest_planning_msg.yaw))
       287            self.publisher_trajectory.publish(msg)
       288
       289        def ego_vel_cmd_pub(self):
       290            msg = TrajectorySetpoint()
       291            msg.timestamp = int(self.get_clock().now().nanoseconds / 1000)
       292            planning_position = np.array([self.latest_planning_msg.position.x,
       293                                        self.latest_planning_msg.position.y,
       294                                        self.latest_planning_msg.position.z])
       295            planning_velocity = np.array([self.latest_planning_msg.velocity.x,
       296                                        self.latest_planning_msg.velocity.y,
       297                                        self.latest_planning_msg.velocity.z])
       298            inv_ros_to_fmu = np.linalg.inv(self.ros_to_fmu)
       299            planning_position = inv_ros_to_fmu @ planning_position
       300            planning_velocity = inv_ros_to_fmu @ planning_velocity
       301            # msg.position[0] = planning_position[0]
       302            # msg.position[1] = planning_position[1]
       303            # msg.position[2] = planning_position[2]
       304            # msg.velocity[0] = planning_velocity[0]
       305            # msg.velocity[1] = planning_velocity[1]
       306            # msg.velocity[2] = planning_velocity[2]
       307            current_position = np.array([0.0, 0.0, 0.0])
       308            if (self.vehicle_local_position_received and not self.vehicle_visual_odom_received):
       309                current_position[0] = self.vehicle_local_position.x
       310                current_position[1] = self.vehicle_local_position.y
       311                current_position[2] = self.vehicle_local_position.z
       312            elif (self.vehicle_visual_odom_received):
       313                current_position[0] = self.vehicle_visual_odom.position[0]
       314                current_position[1] = self.vehicle_visual_odom.position[1]
       315                current_position[2] = self.vehicle_visual_odom.position[2]
       316            msg.position[0] = float('nan')
       317            msg.position[1] = float('nan')
       318            msg.position[2] = float('nan')
       319            msg.velocity[0] = 0.98* (planning_position[0] - current_position[0]) + planning_velocity[0]
       320            msg.velocity[1] = 0.98* (planning_position[1] - current_position[1]) + planning_velocity[1]
       321            msg.velocity[2] = 1.00* (planning_position[2] - current_position[2]) + planning_velocity[2]
       322            yaw_enu = self.latest_planning_msg.yaw
       323            msg.yaw = np.arctan2(np.cos(yaw_enu),np.sin(yaw_enu))
       324            # msg.yaw = np.arccos(np.sin(self.latest_planning_msg.yaw))
       325            self.publisher_trajectory.publish(msg)
       326
       327        def cmdloop_callback(self):
       328            self.publish_offboard_control_heartbeat_signal()
       329            if self.control_mode == 'm':
       330                self.get_logger().info("manual control")
       331                return
       332
       333            if self.control_mode == 't':
       334                if self.nav_state != VehicleStatus.NAVIGATION_STATE_OFFBOARD:
       335                    # self.publish_offboard_control_heartbeat_signal()
       336                    self.engage_offboard_mode()
       337                if self.arming_state != VehicleStatus.ARMING_STATE_ARMED:
       338                    self.arm()
       339                self.offboard_hover_des_set = False
       340                self.position_msg_pub()
       341                self.get_logger().info("takeoff")
       342                return
       343
       344            if self.control_mode == 'p':
       345                self.takeoff_hover_des_set = False
       346                self.hover_cmd_pub()
       347                self.get_logger().info("position mode")
       348                return
       349
       350            if (self.control_mode == 'o' and not self.planning_pos_command_received):
       351                self.in_position_hold = True
       352                # self.enter_position_mode()
       353                self.takeoff_hover_des_set = False
       354                self.hover_cmd_pub()
       355                self.get_logger().info("No command in offboard, return to position mode")
       356                return
       357
       358            if (self.control_mode == 'o' and self.planning_pos_command_received):
       359                if self.nav_state != VehicleStatus.NAVIGATION_STATE_OFFBOARD:
       360                    # self.publish_offboard_control_heartbeat_signal()
       361                    self.engage_offboard_mode()
       362                if (self.nav_state == VehicleStatus.NAVIGATION_STATE_OFFBOARD):
       363                        # self.rate_setpoint_msg_pub()
       364                        # self.position_msg_pub()
       365                        if self.latest_planning_msg is not None:
       366                            self.offboard_hover_des_set = False
       367                            self.takeoff_hover_des_set = False
       368                            self.ego_cmd_pub()
       369                            self.get_logger().info("offboard velocity")
       370                            return
       371                        else:
       372                            self.in_position_hold = True
       373                            # self.enter_position_mode()
       374                            self.hover_cmd_pub()
       375                            self.get_logger().info("hhhhh")
       376                            return
       377
       378            if self.control_mode == 'l':
       379                self.land()
       380                return
       381
       382            if self.control_mode == 'd':
       383                self.disarm()
       384                return
       385
       386
       387    def main(args=None):
       388        rclpy.init(args=args)
       389
       390        offboard_control = OffboardControl()
         1    from launch import LaunchDescription
         2    from launch.actions import ExecuteProcess, DeclareLaunchArgument, IncludeLaunchDescription
         3    from launch.substitutions import LaunchConfiguration
         4    from launch_ros.actions import Node
         5    from launch.launch_description_sources import PythonLaunchDescriptionSource
         6    from ament_index_python.packages import get_package_share_directory
         7
         8    import os
         9
        10    def generate_launch_description():
        11
        12        # mavros start up
        13        mavros_start_cmd = ExecuteProcess(
        14            cmd = ["ros2 launch",
        15            "mavros",
        16            "px4.launch",
        17            "fcu_url:=udp://:14540@127.0.0.1:14555"],
        18            output = "both",
        19            shell = True
        20        )
        21
        22        # Micro XRCE Agent（PX4 <-> ROS2）
        23        micro_xrce_start_cmd = ExecuteProcess(
        24            cmd=['MicroXRCEAgent', 'udp4', '-p', '8888'],
        25            shell=False,
        26            output='screen'
        27        )
        28
        29        # acquire PX4 path
        30        PX4_DIR = os.path.expanduser('~/PX4-Autopilot')
        31        PX4_BIN = os.path.join(PX4_DIR, 'build/px4_sitl_default/bin/px4')
        32
        33        # 1st PX4 instance
        34        px4_instance0 = ExecuteProcess(
        35            cmd=[
        36                PX4_BIN,
        37                '-i', '0'
        38            ],
        39            additional_env={
        40                'PX4_GZ_STANDALONE': '1',
        41                'PX4_SYS_AUTOSTART': '4001',
        42                'PX4_GZ_MODEL_POSE': '-6,0',
        43                'PX4_SIM_MODEL': 'gz_x500_depth',
        44                'PX4_PARAM_NAV_DLL_ACT': '0'  # 0：无需地面站；2：需要地面站，失联返航
        45                # 同步修改 ～/PX4-Autopilot/ROMFS/px4fmu_common/init.d-posix/airframes/4001_gz_x500
        46                # param set-default NAV_DLL_ACT ${PX4_PARAM_NAV_DLL_ACT:-2}
        47            },
        48
        49            output='screen'
        50        )
        51
        52        # 2nd PX4 instance
        53        px4_instance1 = ExecuteProcess(
        54            cmd=[PX4_BIN, '-i', '1'],
        55            additional_env={
        56                'PX4_GZ_STANDALONE': '1',
        57                'PX4_SYS_AUTOSTART': '4001',
        58                'PX4_GZ_MODEL_POSE': '0,2',
        59                'PX4_SIM_MODEL': 'gz_x500'
        60            },
        61            output='screen'
        62        )
        63
        64        # launch gazebo
        65        gazebo_start_cmd = ExecuteProcess(
        66                cmd=[
        67                    'gz', 'sim',
        68                    # LaunchConfiguration('world'),
        69                    # '--verbose'
        70                ],
        71                shell=False,
        72                output='screen'
        73        )
        74
        75        # home path
        76        home_dir = os.path.expanduser('~')
        77
        78        # gazebo simulation startup script
        79        gazebo_simulation_cmd = ExecuteProcess(
        80            cmd=[
        81                'python3',
        82                home_dir+'/sitl_proj/gazebo_start/simulation-gazebo',
        83            ],
        84            output='screen'
        85        )
        86
        87        # launch ros_gz_bridge parameter_bridge
        88        depth_bridge_node = Node(
        89            package='ros_gz_bridge',
        90            executable='parameter_bridge',
        91            name='depth_camera_bridge',
        92            arguments=[
        93                '/depth_camera@sensor_msgs/msg/Image@gz.msgs.Image',
        94            ],
        95            output='screen'
        96        )
        97
        98        lidar_point_bridge_node = Node(
        99            package='ros_gz_bridge',
       100            executable='parameter_bridge',
       101            name='lidar_points_bridge',
       102            arguments=[
       103                '/world/default/model/x500_lidar_2d_0/link/link/sensor/lidar_2d_v2/scan/points@sensor_msgs/msg/PointCloud2@gz.msgs.PointCloudPacked',
       104            ],
       105            remappings=[
       106                ('/world/default/model/x500_lidar_2d_0/link/link/sensor/lidar_2d_v2/scan/points',
       107                '/lidar_points')
       108            ],
       109            output='screen'
       110        )
       111
       112        # best effort depth image publish script
       113        best_effort_depth_img_pub = ExecuteProcess(
       114            cmd=[
       115                'python3',
       116                home_dir+'/sitl_proj/gazebo_start/depth_gz_bridge.py',
       117            ],
       118            output='screen'
       119        )
       120
       121        # best effort lidar points publish script
       122        best_effort_lidar_points_pub = ExecuteProcess(
       123            cmd=[
       124                'python3',
       125                home_dir+'/sitl_proj/gazebo_start/lidar_gz_bridge.py',
       126            ],
       127            output='screen'
       128        )
       129
       130        return LaunchDescription([
       131            mavros_start_cmd,
       132            gazebo_simulation_cmd,
       133            px4_instance0,
       134            # px4_instance1,
       135            micro_xrce_start_cmd,
       136            # lidar_point_bridge_node,
       137            depth_bridge_node,
       138            best_effort_depth_img_pub,
       139            # best_effort_lidar_points_pub,
       140        ])
         1    """Run offboard control here and open mode_key in another terminal."""
         2
         3    from launch import LaunchDescription
         4    from launch.actions import ExecuteProcess
         5    from launch_ros.actions import Node
         6
         7
         8    def generate_launch_description():
         9        """Start the original controller and an interactive key publisher."""
        10        offboard_control = Node(
        11            package='px4_ego_py',
        12            executable='offboard_control_test',
        13            name='ego_pos_command_publisher',
        14            output='screen',
        15            emulate_tty=True,
        16        )
        17
        18        mode_key_terminal = ExecuteProcess(
        19            cmd=[
        20                'gnome-terminal',
        21                '--wait',
        22                '--title=PX4 Mode Key',
        23                '--',
        24                'bash',
        25                '-c',
        26                'ros2 run px4_ego_bringup mode_key',
        27            ],
        28            output='screen',
        29        )
        30
        31        return LaunchDescription([
        32            offboard_control,
        33            mode_key_terminal,
        34        ])
    rg: src/ego-swarm-ros2/planner/plan_env/src/grid_map.cpp: No such file or directory (os error 2)
    src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp:19:int traj_id_;
    src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp:57:    traj_id_ = msg->traj_id;
    src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp:213:    cmd.trajectory_id = traj_id_;
    src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp:240:    auto bspline_sub = node->create_subscription<traj_utils::msg::Bspline>(
    src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp:245:    pos_cmd_pub = node->create_publisher<quadrotor_msgs::msg::PositionCommand>(
    src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp:249:    auto cmd_timer = node->create_wall_timer(
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:61:        exec_timer_ = node_->create_wall_timer(std::chrono::milliseconds(10),
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:64:        safety_timer_ = node_->create_wall_timer(std::chrono::milliseconds(50),
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:67:        // odom_sub_ = node_->create_subscription<nav_msgs::msg::Odometry>(
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:74:        odom_sub_ = node_->create_subscription<nav_msgs::msg::Odometry>(
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:87:            swarm_trajs_sub_ = node_->create_subscription<traj_utils::msg::MultiBsplines>(
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:109:        swarm_trajs_pub_ = node_->create_publisher<traj_utils::msg::MultiBsplines>(pub_topic_name, 10);
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:111:        broadcast_bspline_pub_ = node_->create_publisher<traj_utils::msg::Bspline>(
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:113:        broadcast_bspline_sub_ = node_->create_subscription<traj_utils::msg::Bspline>(
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:121:        bspline_pub_ = node_->create_publisher<traj_utils::msg::Bspline>("planning/bspline", 10);
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:122:        data_disp_pub_ = node_->create_publisher<traj_utils::msg::DataDisp>("planning/data_display", 100);
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:126:            waypoint_sub_ = node_->create_subscription<geometry_msgs::msg::PoseStamped>(
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:127:                "/goal_pose",
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:136:            trigger_sub_ = node_->create_subscription<geometry_msgs::msg::PoseStamped>(
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:203:            end_pt_ = next_wp;
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:499:        case INIT:
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:509:        case WAIT_TARGET:
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:517:        case SEQUENTIAL_START: // for swarm
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:547:        case GEN_NEW_TRAJ:
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:563:        case REPLAN_TRAJ:
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:578:        case EXEC_TRAJ:
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:588:                /* && (end_pt_ - pos).norm() < 0.5 */
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:591:                    (end_pt_ - pos).norm() < no_replan_thresh_)
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:596:                else if ((local_target_pt_ - end_pt_).norm() < 1e-3) // close to the global target
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:612:                    else if ((end_pt_ - pos).norm() > no_replan_thresh_ && t_cur > replan_thresh_)
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:625:        case EMERGENCY_STOP:
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:813:            bspline.traj_id = info->traj_id_;
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:854:        bspline.traj_id = info->traj_id_;
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:908:        bspline.traj_id = info->traj_id_;
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:956:                        cout << "Escape cornor case \"getLocalTarget\"" << endl;
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:977:            local_target_pt_ = end_pt_;
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:981:        if ((end_pt_ - local_target_pt_).norm() < (planner_manager_->pp_.max_vel_ * planner_manager_->pp_.max_vel_) / (2
    ✗ (2) • 0ms

## Assistant

已经确认有两层状态机。EGO 决定何时生成或重规划轨迹，Python 控制节点决定何时把轨迹交给 PX4。这也解释了排查记录里为什么 RViz 已经发出目标、EGO 已经出轨迹，飞机仍停在起飞点。

## Activity

    $ rg --files src/ego-swarm-ros2/planner/plan_env; rg -n 'default=.*ego|world.*default' ../gazebo_start/simulation-gazebo; nl -ba src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp | sed -n '212,262p'; nl -ba src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp | sed -n '170,258p'; nl -ba src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py | sed -n '45,150p'; rg -n 'grid_map/|depthOdomCallback|cam2body|sync_depth_odom|ApproximateTime' src/ego-swarm-ros2/planner/plan_env | head -65; ps -eo args | rg 'offboard_control|ego_planner|auto_takeoff_offboard|MicroXRCEAgent'
    src/ego-swarm-ros2/planner/plan_env/src/library/raycast.cpp
    src/ego-swarm-ros2/planner/plan_env/src/library/obj_predictor.cpp
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp
    src/ego-swarm-ros2/planner/plan_env/src/obj_generator.cpp
    src/ego-swarm-ros2/planner/plan_env/package.xml
    src/ego-swarm-ros2/planner/plan_env/CMakeLists.txt
    src/ego-swarm-ros2/planner/plan_env/include/plan_env/grid_map.h
    src/ego-swarm-ros2/planner/plan_env/include/plan_env/linear_obj_model.h
    src/ego-swarm-ros2/planner/plan_env/include/plan_env/raycast.h
    src/ego-swarm-ros2/planner/plan_env/include/plan_env/obj_predictor.h
    18:    parser.add_argument('--world', help='World to run in Gazebo', required=False, default="ego")
       212
       213                end_vel_.setZero();
       214                have_target_ = true;
       215                have_new_target_ = true;
       216
       217                /*** FSM状态转换 ***/
       218                if (exec_state_ == WAIT_TARGET)
       219                    changeFSMExecState(GEN_NEW_TRAJ, "TRIG");
       220                else
       221                {
       222                    while (exec_state_ != EXEC_TRAJ)
       223                    {
       224                        spin_some(node_);
       225                        std::this_thread::sleep_for(std::chrono::milliseconds(1));
       226                    }
       227                    changeFSMExecState(REPLAN_TRAJ, "TRIG");
       228                }
       229
       230                visualization_->displayGlobalPathList(gloabl_traj, 0.1, 0);
       231            }
       232            else
       233            {
       234                RCLCPP_ERROR(node_->get_logger(), "Unable to generate global trajectory!");
       235            }
       236        }
       237
       238        void EGOReplanFSM::triggerCallback(const std::shared_ptr<const geometry_msgs::msg::PoseStamped>& msg)
       239        {
       240            have_trigger_ = true;
       241            cout << "Triggered!" << endl;
       242            init_pt_ = odom_pos_;
       243        }
       244
       245        void EGOReplanFSM::waypointCallback(const std::shared_ptr<const geometry_msgs::msg::PoseStamped>& msg)
       246        {
       247            if (msg->pose.position.z < -0.1)
       248                return;
       249
       250            cout << "Triggered!" << endl;
       251
       252            init_pt_ = odom_pos_;
       253
       254            Eigen::Vector3d end_wp(msg->pose.position.x, msg->pose.position.y, 1.0);
       255
       256            planNextWaypoint(end_wp);
       257        }
       258
       259        void EGOReplanFSM::odometryCallback(const std::shared_ptr<const nav_msgs::msg::Odometry>& msg)
       260        {
       261            odom_pos_(0) = msg->pose.pose.position.x;
       262            odom_pos_(1) = msg->pose.pose.position.y;
       170        // 统一时间源
       171        rclcpp::Clock clock(RCL_ROS_TIME);
       172        rclcpp::Time time_now = clock.now();
       173        double t_cur = (time_now - start_time_).seconds();
       174
       175        Eigen::Vector3d pos(Eigen::Vector3d::Zero()), vel(Eigen::Vector3d::Zero()), acc(Eigen::Vector3d::Zero()), pos_f;
       176        std::pair<double, double> yaw_yawdot(0, 0);
       177
       178        static rclcpp::Time time_last = clock.now();
       179        if (t_cur < traj_duration_ && t_cur >= 0.0)
       180        {
       181            pos = traj_[0].evaluateDeBoorT(t_cur);
       182            vel = traj_[1].evaluateDeBoorT(t_cur);
       183            acc = traj_[2].evaluateDeBoorT(t_cur);
       184
       185            /*** calculate yaw ***/
       186            yaw_yawdot = calculate_yaw(t_cur, pos, time_now, time_last);
       187            /*** calculate yaw ***/
       188
       189            double tf = min(traj_duration_, t_cur + 2.0);
       190            pos_f = traj_[0].evaluateDeBoorT(tf);
       191        }
       192        else if (t_cur >= traj_duration_)
       193        {
       194            /* hover when finish traj_ */
       195            pos = traj_[0].evaluateDeBoorT(traj_duration_);
       196            vel.setZero();
       197            acc.setZero();
       198
       199            yaw_yawdot.first = last_yaw_;
       200            yaw_yawdot.second = 0;
       201
       202            pos_f = pos;
       203        }
       204        else
       205        {
       206            cout << "[Traj server]: invalid time." << endl;
       207        }
       208        time_last = time_now;
       209
       210        cmd.header.stamp = time_now;
       211        cmd.header.frame_id = "world";
       212        cmd.trajectory_flag = quadrotor_msgs::msg::PositionCommand::TRAJECTORY_STATUS_READY;
       213        cmd.trajectory_id = traj_id_;
       214
       215        cmd.position.x = pos(0);
       216        cmd.position.y = pos(1);
       217        cmd.position.z = pos(2);
       218
       219        cmd.velocity.x = vel(0);
       220        cmd.velocity.y = vel(1);
       221        cmd.velocity.z = vel(2);
       222
       223        cmd.acceleration.x = acc(0);
       224        cmd.acceleration.y = acc(1);
       225        cmd.acceleration.z = acc(2);
       226
       227        cmd.yaw = yaw_yawdot.first;
       228        cmd.yaw_dot = yaw_yawdot.second;
       229
       230        last_yaw_ = cmd.yaw;
       231
       232        pos_cmd_pub->publish(cmd);
       233    }
       234
       235    int main(int argc, char** argv)
       236    {
       237        rclcpp::init(argc, argv);
       238        auto node = rclcpp::Node::make_shared("traj_server");
       239
       240        auto bspline_sub = node->create_subscription<traj_utils::msg::Bspline>(
       241            "planning/bspline",
       242            10,
       243            bsplineCallback);
       244
       245        pos_cmd_pub = node->create_publisher<quadrotor_msgs::msg::PositionCommand>(
       246            "/position_cmd",
       247            50);
       248
       249        auto cmd_timer = node->create_wall_timer(
       250            std::chrono::milliseconds(10),
       251            cmdCallback);
       252
       253        /* control parameter */
       254        cmd.kx[0] = pos_gain[0];
       255        cmd.kx[1] = pos_gain[1];
       256        cmd.kx[2] = pos_gain[2];
       257
       258        cmd.kv[0] = vel_gain[0];
        45
        46        use_dynamic = LaunchConfiguration('use_dynamic', default=True)
        47        use_dynamic_cmd = DeclareLaunchArgument('use_dynamic', default_value=use_dynamic, description='Use Drone Simulation Considering Dynamics or Not')
        48
        49        world2map_static_tf = Node(
        50            package="tf2_ros",
        51            executable="static_transform_publisher",
        52            name="world_to_map_broadcaster",
        53            output="screen",
        54            arguments=[
        55                "0", "0", "0",              # x y z
        56                "0", "0", "0",              # roll pitch yaw
        57                "world", "map"
        58            ]
        59        )
        60
        61        odom2baselink_static_tf = Node(
        62            package="tf2_ros",
        63            executable="static_transform_publisher",
        64            name="odom_to_base_broadcaster",
        65            output="screen",
        66            arguments=[
        67                "0", "0", "0",              # x y z
        68                "0", "0", "0",              # roll pitch yaw
        69                "odom", "base_link"
        70            ]
        71        )
        72
        73        # Include advanced parameters
        74        advanced_param_include = IncludeLaunchDescription(
        75            PythonLaunchDescriptionSource(os.path.join(
        76                get_package_share_directory('ego_planner'), 'launch', 'advanced_param.launch.py')),
        77            launch_arguments={
        78                'drone_id': drone_id,
        79                'map_size_x_': map_size_x,
        80                'map_size_y_': map_size_y,
        81                'map_size_z_': map_size_z,
        82                'odometry_topic': odom_topic,
        83                'depth_topic': depth_topic,
        84                'cloud_topic': cloud_topic,
        85
        86                'max_vel': str(0.8),
        87                'max_acc': str(1.0),
        88                'planning_horizon': str(7.5),
        89                'use_distinctive_trajs': 'True',
        90                'flight_type': str(1),
        91                'point_num': str(4),
        92                'point0_x': str(15.0),
        93                'point0_y': str(0.0),
        94                'point0_z': str(1.0),
        95
        96                'point1_x': str(-15.0),
        97                'point1_y': str(0.0),
        98                'point1_z': str(1.0),
        99
       100                'point2_x': str(15.0),
       101                'point2_y': str(0.0),
       102                'point2_z': str(1.0),
       103
       104                'point3_x': str(-15.0),
       105                'point3_y': str(0.0),
       106                'point3_z': str(1.0),
       107
       108                'point4_x': str(15.0),
       109                'point4_y': str(0.0),
       110                'point4_z': str(1.0),
       111            }.items()
       112        )
       113
       114        # Trajectory server node
       115        traj_server_node = Node(
       116            package='ego_planner',
       117            executable='traj_server',
       118            name=['drone_', drone_id, '_traj_server'],
       119            output='screen',
       120            remappings=[
       121                ('position_cmd', ['drone_', drone_id, '_planning/pos_cmd']),
       122                ('planning/bspline', ['drone_', drone_id, '_planning/bspline'])
       123            ],
       124            parameters=[
       125                {'traj_server/time_forward': 1.0}
       126            ]
       127        )
       128
       129        ld = LaunchDescription()
       130
       131        ld.add_action(map_size_x_cmd)
       132        ld.add_action(map_size_y_cmd)
       133        ld.add_action(advanced_param_include)
       134        ld.add_action(world2map_static_tf)
       135        ld.add_action(odom2baselink_static_tf)
       136        ld.add_action(traj_server_node)
       137
       138        return ld
    src/ego-swarm-ros2/planner/plan_env/include/plan_env/grid_map.h:98:    Eigen::Matrix4d cam2body_;
    src/ego-swarm-ros2/planner/plan_env/include/plan_env/grid_map.h:204:    void depthOdomCallback(const sensor_msgs::msg::Image::ConstPtr& img, const nav_msgs::msg::Odometry::ConstPtr& odom);
    src/ego-swarm-ros2/planner/plan_env/include/plan_env/grid_map.h:225:    typedef message_filters::sync_policies::ApproximateTime<sensor_msgs::msg::Image, nav_msgs::msg::Odometry>
    src/ego-swarm-ros2/planner/plan_env/include/plan_env/grid_map.h:227:    typedef message_filters::sync_policies::ApproximateTime<sensor_msgs::msg::Image, geometry_msgs::msg::PoseStamped>
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:14:    node_->declare_parameter("grid_map/resolution", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:15:    node_->declare_parameter("grid_map/map_size_x", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:16:    node_->declare_parameter("grid_map/map_size_y", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:17:    node_->declare_parameter("grid_map/map_size_z", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:18:    node_->declare_parameter("grid_map/local_update_range_x", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:19:    node_->declare_parameter("grid_map/local_update_range_y", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:20:    node_->declare_parameter("grid_map/local_update_range_z", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:21:    node_->declare_parameter("grid_map/obstacles_inflation", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:22:    node_->declare_parameter("grid_map/fx", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:23:    node_->declare_parameter("grid_map/fy", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:24:    node_->declare_parameter("grid_map/cx", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:25:    node_->declare_parameter("grid_map/cy", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:26:    node_->declare_parameter("grid_map/use_depth_filter", true);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:27:    node_->declare_parameter("grid_map/depth_filter_tolerance", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:28:    node_->declare_parameter("grid_map/depth_filter_maxdist", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:29:    node_->declare_parameter("grid_map/depth_filter_mindist", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:30:    node_->declare_parameter("grid_map/depth_filter_margin", -1);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:31:    node_->declare_parameter("grid_map/k_depth_scaling_factor", -1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:32:    node_->declare_parameter("grid_map/skip_pixel", -1);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:33:    node_->declare_parameter("grid_map/p_hit", 0.70);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:34:    node_->declare_parameter("grid_map/p_miss", 0.35);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:35:    node_->declare_parameter("grid_map/p_min", 0.12);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:36:    node_->declare_parameter("grid_map/p_max", 0.97);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:37:    node_->declare_parameter("grid_map/p_occ", 0.80);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:38:    node_->declare_parameter("grid_map/min_ray_length", -0.1);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:39:    node_->declare_parameter("grid_map/max_ray_length", -0.1);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:40:    node_->declare_parameter("grid_map/visualization_truncate_height", -0.1);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:41:    node_->declare_parameter("grid_map/virtual_ceil_height", -0.1);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:42:    node_->declare_parameter("grid_map/virtual_ceil_yp", -0.1);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:43:    node_->declare_parameter("grid_map/virtual_ceil_yn", -0.1);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:44:    node_->declare_parameter("grid_map/show_occ_time", false);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:45:    node_->declare_parameter("grid_map/pose_type", 1);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:46:    node_->declare_parameter("grid_map/frame_id", "world");
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:47:    node_->declare_parameter("grid_map/local_map_margin", 1);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:48:    node_->declare_parameter("grid_map/ground_height", 1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:49:    node_->declare_parameter("grid_map/odom_depth_timeout", 1.0);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:51:    node_->get_parameter("grid_map/resolution", mp_.resolution_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:52:    node_->get_parameter("grid_map/map_size_x", x_size);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:53:    node_->get_parameter("grid_map/map_size_y", y_size);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:54:    node_->get_parameter("grid_map/map_size_z", z_size);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:55:    node_->get_parameter("grid_map/local_update_range_x", mp_.local_update_range_(0));
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:56:    node_->get_parameter("grid_map/local_update_range_y", mp_.local_update_range_(1));
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:57:    node_->get_parameter("grid_map/local_update_range_z", mp_.local_update_range_(2));
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:58:    node_->get_parameter("grid_map/obstacles_inflation", mp_.obstacles_inflation_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:59:    node_->get_parameter("grid_map/fx", mp_.fx_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:60:    node_->get_parameter("grid_map/fy", mp_.fy_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:61:    node_->get_parameter("grid_map/cx", mp_.cx_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:62:    node_->get_parameter("grid_map/cy", mp_.cy_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:63:    node_->get_parameter("grid_map/use_depth_filter", mp_.use_depth_filter_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:64:    node_->get_parameter("grid_map/depth_filter_tolerance", mp_.depth_filter_tolerance_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:65:    node_->get_parameter("grid_map/depth_filter_maxdist", mp_.depth_filter_maxdist_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:66:    node_->get_parameter("grid_map/depth_filter_mindist", mp_.depth_filter_mindist_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:67:    node_->get_parameter("grid_map/depth_filter_margin", mp_.depth_filter_margin_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:68:    node_->get_parameter("grid_map/k_depth_scaling_factor", mp_.k_depth_scaling_factor_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:69:    node_->get_parameter("grid_map/skip_pixel", mp_.skip_pixel_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:70:    node_->get_parameter("grid_map/p_hit", mp_.p_hit_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:71:    node_->get_parameter("grid_map/p_miss", mp_.p_miss_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:72:    node_->get_parameter("grid_map/p_min", mp_.p_min_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:73:    node_->get_parameter("grid_map/p_max", mp_.p_max_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:74:    node_->get_parameter("grid_map/p_occ", mp_.p_occ_);
    src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:75:    node_->get_parameter("grid_map/min_ray_length", mp_.min_ray_length_);
    /bin/bash -c rg --files src/ego-swarm-ros2/planner/plan_env; rg -n 'default=.*ego|world.*default' ../gazebo_start/simulation-gazebo; nl -ba src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp | sed -n '212,262p'; nl -ba src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp | sed -n '170,258p'; nl -ba src/ego-swarm-ros2/planner/ego_planner/launch/single_uav_gazebo.launch.py | sed -n '45,150p'; rg -n 'grid_map/|depthOdomCallback|cam2body|sync_depth_odom|ApproximateTime' src/ego-swarm-ros2/planner/plan_env | head -65; ps -eo args | rg 'offboard_control|ego_planner|auto_takeoff_offboard|MicroXRCEAgent'
    rg offboard_control|ego_planner|auto_takeoff_offboard|MicroXRCEAgent
    ✓ • 0ms

## Activity

    mcp tool: codex_apps/github.fetch_file({"repository_full_name":"DongnanHu6556/ego-planner-ros2-sim","path":"px4_sitl_ros2.launch.py"}) · Completed
    Action completed.
    structured result: {"content":"from launch import LaunchDescription\nfrom launch.actions import ExecuteProcess, DeclareLaunchArgument, IncludeLaunchDescription\nfrom launch.substitutions import LaunchConfiguration\nfrom launch_ros.actions import Node\nfrom launch.launch_description_sources import PythonLaunchDescriptionSource\nfrom ament_index_python.packages import get_package_share_directory\n\nimport os\n\ndef generate_launch_description():\n\n    # mavros start up\n    mavros_start_cmd = ExecuteProcess(\n        cmd = [\"ros2 launch\",\n        \"mavros\",\n        \"px4.launch\",\n        \"fcu_url:=udp://:14540@127.0.0.1:14555\"],\n        output = \"both\",\n        shell = True\n    )\n\n    # Micro XRCE Agent（PX4 <-> ROS2）\n    micro_xrce_start_cmd = ExecuteProcess(\n        cmd=['MicroXRCEAgent', 'udp4', '-p', '8888'],\n        shell=False,\n        output='screen'\n    )\n\n    # acquire PX4 path\n    PX4_DIR = os.path.expanduser('~/PX4-Autopilot')\n    PX4_BIN = os.path.join(PX4_DIR, 'build/px4_sitl_default/bin/px4')\n\n    # 1st PX4 instance\n    px4_instance0 = ExecuteProcess(\n        cmd=[\n            PX4_BIN,\n            '-i', '0'\n        ],\n        additional_env={\n            'PX4_GZ_STANDALONE': '1',\n            'PX4_SYS_AUTOSTART': '4001',\n            'PX4_GZ_MODEL_POSE': '-6,0',\n            'PX4_SIM_MODEL': 'gz_x500_depth'\n        },\n        output='screen'\n    )\n\n    # 2nd PX4 instance\n    px4_instance1 = ExecuteProcess(\n        cmd=[PX4_BIN, '-i', '1'],\n        additional_env={\n            'PX4_GZ_STANDALONE': '1',\n            'PX4_SYS_AUTOSTART': '4001',\n            'PX4_GZ_MODEL_POSE': '0,2',\n            'PX4_SIM_MODEL': 'gz_x500'\n        },\n        output='screen'\n    )\n\n    # launch gazebo\n    gazebo_start_cmd = ExecuteProcess(\n            cmd=[\n                'gz', 'sim',\n                # LaunchConfiguration('world'),\n                # '--verbose'\n            ],\n            shell=False,\n            output='screen'\n    )\n\n    # home path\n    home_dir = os.path.expanduser('~')\n\n    # gazebo simulation startup script\n    gazebo_simulation_cmd = ExecuteProcess(\n        cmd=[\n            'python3',\n            home_dir+'/ros_proj/gazebo_start/simulation-gazebo',\n        ],\n        output='screen'\n    )\n\n    # launch ros_gz_bridge parameter_bridge\n    depth_bridge_node = Node(\n        package='ros_gz_bridge',\n        executable='parameter_bridge',\n        name='depth_camera_bridge',\n        arguments=[\n            '/depth_camera@sensor_msgs/msg/Image@gz.msgs.Image',\n        ],\n        output='screen'\n    )\n\n    lidar_point_bridge_node = Node(\n        package='ros_gz_bridge',\n        executable='parameter_bridge',\n        name='lidar_points_bridge',\n        arguments=[\n            '/world/default/model/x500_lidar_2d_0/link/link/sensor/lidar_2d_v2/scan/points@sensor_msgs/msg/PointCloud2@gz.msgs.PointCloudPacked',\n        ],\n        remappings=[\n            ('/world/default/model/x500_lidar_2d_0/link/link/sensor/lidar_2d_v2/scan/points',\n            '/lidar_points')\n        ],\n        output='screen'\n    )\n\n    # best effort depth image publish script\n    best_effort_depth_img_pub = ExecuteProcess(\n        cmd=[\n            'python3',\n            home_dir+'/ros_proj/gazebo_start/depth_gz_bridge.py',\n        ],\n        output='screen'\n    )\n\n    # best effort lidar points publish script\n    best_effort_lidar_points_pub = ExecuteProcess(\n        cmd=[\n            'python3',\n            home_dir+'/ros_proj/gazebo_start/lidar_gz_bridge.py',\n        ],\n        output='screen'\n    )\n\n    return LaunchDescription([\n        mavros_start_cmd,\n        gazebo_simulation_cmd,\n        px4_instance0,\n        # px4_instance1,\n        micro_xrce_start_cmd,\n        # lidar_point_bridge_node,\n        depth_bridge_node,\n        best_effort_depth_img_pub,\n        # best_effort_lidar_points_pub,\n    ])\n","encoding":"utf-8","sha":"8ab0cbecba4731076c9da8f7eb3ff5b88830e681","display_url":"https://github.com/DongnanHu6556/ego-planner-ros2-sim/blob/main/px4_sitl_ros2.launch.py","display_title":"px4_sitl_ros2.launch.py"}

## Activity

    $ rg -n 'cam2body_|sync_depth_odom|depthOdomCallback|CAMERA_ODOM|proj_points_' src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp | head -32; git -C src/ego-swarm-ros2 diff --stat; rg -n 'COLCON_IGNORE' --files-with-matches -g 'COLCON_IGNORE' src; ls -a src/ego-swarm-ros2/utils/px4_msgs
    130:    md_.proj_points_.resize(640 * 480 / mp_.skip_pixel_ / mp_.skip_pixel_);
    131:    md_.proj_points_cnt = 0;
    133:    md_.cam2body_ << 0.0, 0.0, 1.0, 0.0,
    166:            std::bind(&GridMap::depthOdomCallback, this, std::placeholders::_1, std::placeholders::_2));
    263:    // md_.proj_points_.clear();
    264:    md_.proj_points_cnt = 0;
    294:                md_.proj_points_[md_.proj_points_cnt++] = proj_pt;
    348:                    md_.proj_points_[md_.proj_points_cnt++] = pt_world;
    362:                                md_.proj_points_[md_.proj_points_cnt++] = pt_world;
    367:                            md_.proj_points_[md_.proj_points_cnt++] = pt_world;
    384:    // if (md_.proj_points_.size() == 0)
    385:    if (md_.proj_points_cnt == 0)
    408:    for (int i = 0; i < md_.proj_points_cnt; ++i)
    410:        pt_w = md_.proj_points_[i];
    1023:    Eigen::Quaterniond cam2body_q = Eigen::Quaterniond(odom->pose.pose.orientation.w,
    1027:    Eigen::Matrix3d cam2body_r_m = cam2body_q.toRotationMatrix();
    1028:    md_.cam2body_.block<3, 3>(0, 0) = cam2body_r_m;
    1029:    md_.cam2body_(0, 3) = odom->pose.pose.position.x;
    1030:    md_.cam2body_(1, 3) = odom->pose.pose.position.y;
    1031:    md_.cam2body_(2, 3) = odom->pose.pose.position.z;
    1032:    md_.cam2body_(3, 3) = 1.0;
    1035:void GridMap::depthOdomCallback(const sensor_msgs::msg::Image::ConstPtr& img,
    1051:    Eigen::Matrix4d cam_T = body2world * md_.cam2body_;
     .../include/drone_detect/drone_detector.h           |  2 +-
     planner/ego_planner/launch/advanced_param.launch.py | 21 ++++++++++++++-------
     .../ego_planner/launch/single_uav_gazebo.launch.py  | 11 ++++++-----
     planner/plan_env/include/plan_env/grid_map.h        |  2 +-
     4 files changed, 22 insertions(+), 14 deletions(-)
    .
    ..
    .github
    .gitignore
    CMakeLists.txt
    CONTRIBUTING.md
    LICENSE
    README.md
    msg
    package.xml
    srv
    ✓ • 0ms

## Assistant

你的项目是一个**单机 PX4 SITL 闭环**。Gazebo 模拟飞行器和深度相机，EGO-Planner 根据深度图和里程计生成局部轨迹，Python 状态机选择起飞、驻留或跟踪轨迹，PX4 执行底层飞控。整体分工沿用了你给的参考仓库，你本地的改动主要集中在运行环境、相机参数和地图范围。 [参考仓库](https://github.com/DongnanHu6556/ego-planner-ros2-sim)

### 数据怎么流动

```mermaid
flowchart LR
    G["Gazebo · x500 深度相机"] -->|"ros_gz_bridge + 深度转发"| M["GridMap · 局部占据地图"]
    P["PX4 SITL"] -->|"MAVROS · 本地里程计"| M
    P -->|"MAVROS · 本地里程计"| E["EGO · 规划状态机"]
    M --> E
    R["RViz · 2D Goal Pose"] -->|"/goal_pose"| E
    E -->|"B 样条"| T["traj_server"]
    T -->|"/drone_0_planning/pos_cmd"| F["Python · 飞行控制状态机"]
    K["mode_key.py"] -->|"/mode_key"| F
    F -->|"Micro XRCE-DDS · Offboard 指令和设定值"| P
    P -->|"SITL · 控制输出"| G
```

- **感知与建图。** Gazebo 深度图经 `ros_gz_bridge` 和 `depth_gz_bridge.py` 转发到 `/depth_camera_bestef`。`GridMap` 将它与 `/mavros/local_position/odom` 近似时间同步，结合相机内外参生成局部膨胀占据地图。RViz 的 `map inflate` 显示的是这张地图，所以它只会反映相机观测到的障碍。 [SITL 启动文件](/home/li/PX4-Autopilot/launch/px4_sitl_ros2.launch.py:87) · [地图实现](/home/li/sitl_proj/ego_ws/src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:133)
- **规划与采样。** RViz 通过 `/goal_pose` 给出目标。当前代码取点击位置的 XY，把目标高度固定为 1.0 m。EGO 根据当前里程计和占据地图生成 B 样条，`traj_server` 按 10 ms 定时采样，向 `/drone_0_planning/pos_cmd` 发布位置、速度和偏航等参考值。轨迹结束后，采样器继续发布终点驻留指令。 [目标回调](/home/li/sitl_proj/ego_ws/src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:245) · [轨迹采样](/home/li/sitl_proj/ego_ws/src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp:170)
- **指令执行。** Python 节点读取 PX4 的飞行模式、解锁状态和本地位置，把 EGO 的位置、速度和偏航从 ENU 转为 NED，再通过 `/fmu/in/trajectory_setpoint` 发给 PX4。这里有两条并行的通信链路：MAVROS 给规划侧提供里程计，Micro XRCE-DDS 承载 `/fmu/...` 的飞控消息。 [控制节点](/home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py:64) · [坐标转换](/home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py:266)

### 两层状态机各管什么

| 状态机 | 职责 |
|---|---|
| EGO 的 `EGOReplanFSM` | 等待目标、生成轨迹、执行、重规划和紧急停止。 |
| Python 的 `offboard_control_test` | 根据键盘模式选择发给 PX4 的设定值。`t` 请求 Offboard 和解锁，并持续发送起飞驻留点。`o` 在收到规划指令且 PX4 进入 Offboard 后转发轨迹，尚未收到轨迹时发送悬停设定值。 |

这解释了你记录里的现象：**`t` 阶段 PX4 就可能已经处于 Offboard，但 Python 仍在发送起飞驻留点。** 此时 EGO 可以正常出轨迹，飞机要等控制节点切到 `o` 分支才开始跟踪。排查时可以分别看 `/drone_0_planning/pos_cmd` 和 `/fmu/in/trajectory_setpoint`，前者反映规划输出，后者反映控制节点实际送给 PX4 的设定值。 [规划状态机](/home/li/sitl_proj/ego_ws/src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:499) · [飞行控制分支](/home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py:327) · [本地复测记录](/home/li/sitl_proj/my_record/ego_sitl_rviz_debug.md:10)

### 你这套目前验证到了哪一步

你本地使用 Ubuntu 24.04、ROS 2 Jazzy 和 PX4 1.17，并将单机地图改为 **40 × 30 × 4 m**，深度相机内参改为与 **320 × 240** 图像匹配的 OAK-D Lite 参数。仿真记录显示，固定机位下能在 RViz 区分障碍区域，约 1 m 的短程目标已经完成闭环跟踪，记录中的水平误差降到约 0.21 m。转向后的地图一致性仍待验证，记录里也还没有带障碍绕行的闭环结果。本次结论来自本地源码、仿真记录和上游仓库对照。 [本地环境](/home/li/sitl_proj/README.md:9) · [复测记录](/home/li/sitl_proj/my_record/ego_sitl_rviz_debug.md:5)

## User

这个水平误差0.21算大算小啊

## Assistant

**如果这次只是验证 PX4 SITL 的短程跟踪闭环，0.21 m 可以接受。如果飞机稳定悬停后仍离目标 21 cm，对这次约 1 m 的移动来说，偏差就比较明显。**

你记录里写的是“水平误差降到约 0.21 m”，没有说明这是到点后稳定下来的误差，还是某一时刻的读数。这两种情况的判断不同：

- **稳定悬停后仍偏 21 cm**：这是到点精度。按 10 cm 的验收标准就超标，按 30 cm 的标准则达标。
- **飞行途中离目标还有 21 cm**：这只能说明当时离终点多远。要判断跟踪精度，应该比较**同一时刻**的实际位置和 `traj_server` 发布的参考位置。

结合现有记录，我会把这次结果定为**短程跟踪闭环已跑通，到点精度待确认**。最有用的补测是用同一坐标系比较 RViz 目标和 MAVROS 实际位置，取飞机稳定悬停后几秒的平均水平误差。

## User

ok误差问题先不管，那是后续优化的事情。
我发现我的状态机代码并不是很合理，首先这两个终端可以和在一起吗？比如说某个时刻我输入t、o、l等，输出显示相关的状态信息，关于t 对应takeoff，l对应land等的提示只在第一行显示一变就行；另外[INFO] [1797320560.952195401] [ego_pos_command_publisher]: offboard velocity
的刷新频率可以适当增加一点。
你先给出思路以及预期显示结果
~/px4_ego$ ros2 run px4_ego_py offboard_control_test和python3 mode.py

## Assistant

可以合到一个终端。建议把键盘输入合进 `offboard_control_test`，这样只运行一次 `ros2 run px4_ego_py offboard_control_test`，就能在同一个窗口按 `t`、`o`、`l` 并查看状态。

### 实现思路

- **第一行固定显示按键说明**，启动时写一次。按键无需回车，也无需切换终端。
- **第二行显示请求和实际状态**。按 `o` 后，先显示「等待规划指令」或「等待 PX4 确认 Offboard」，满足条件后再显示「轨迹跟踪中」。按 `l` 后先显示「已请求降落」，收到 PX4 状态反馈后再更新。
- **第三行原地刷新运行数据**，例如 PX4 模式、解锁状态、高度、最近一条规划指令距今多久。当前 `offboard velocity` 日志写在 20 ms 的控制循环里，跟踪时理论上每秒打印约 50 条。建议控制循环继续以 **50 Hz** 运行，屏幕状态独立以 **10 Hz** 原地刷新，频率做成参数，想看得更细时可以单独调高。跟踪状态显示为「轨迹跟踪中」，对应当前代码实际发送的位置设定值和速度前馈。

### 预期显示

按 `t`，起飞过程中：

```text
[t] 起飞   [o] 跟踪轨迹   [p] 悬停   [l] 降落   [q] 退出界面
状态  起飞中
PX4   OFFBOARD | 已解锁 | 高度 0.63 m
```

按 `o`，轨迹到达之后：

```text
[t] 起飞   [o] 跟踪轨迹   [p] 悬停   [l] 降落   [q] 退出界面
状态  轨迹跟踪中
PX4   OFFBOARD | 已解锁 | 高度 0.98 m | 最近规划指令 12 ms 前
```

按 `l`，PX4 确认降落之后：

```text
[t] 起飞   [o] 跟踪轨迹   [p] 悬停   [l] 降落   [q] 退出界面
状态  降落中
PX4   AUTO_LAND | 已解锁 | 高度 0.42 m
```

这里是**同一个界面的三个时刻**。第一行一直在原位，下面两行随状态更新，终端不会被重复的 INFO 日志刷屏。

## User

[INFO] [1797320558.772052887] [ego_pos_command_publisher]: offboard velocity
原来的这种信息格式我想保留的

## Assistant

可以保留 **ROS 2 原生 INFO 日志格式**，包括时间戳、节点名和原来的 `offboard velocity` 文案。合并后的终端顶部固定显示一行按键提示，下面按时间追加日志。

```text
[t] takeoff   [o] offboard   [p] hold   [l] land

[INFO] [1797320555.123456789] [ego_pos_command_publisher]: takeoff
[INFO] [1797320558.772052887] [ego_pos_command_publisher]: offboard velocity
[INFO] [1797320559.272052887] [ego_pos_command_publisher]: offboard velocity
[INFO] [1797320559.772052887] [ego_pos_command_publisher]: offboard velocity
[INFO] [1797320560.301234567] [ego_pos_command_publisher]: landing requested
```

`takeoff` 和 `landing requested` 在进入对应状态时各打一次。`offboard velocity` 在开始跟踪时立即打一次，之后按可配置频率持续输出。上面用 **2 Hz** 举例，想看得更密可以调到 **5 Hz**。日志频率独立于原有的 **50 Hz** 控制循环。

## User

好了，开始实现把，另外我把原来的两个功能包删除掉了，不知道会不会影响原有的xml，cfg文件

## Assistant

我会先检查 `~/px4_ego` 里剩下的包和配置引用，再把键盘输入合进控制节点，保留原生 ROS 2 INFO 日志。

## Activity

    $ ls -a /home/li/px4_ego; git -C /home/li/px4_ego status --short; rg --files --hidden /home/li/px4_ego -g '!**/.git/**' -g '!**/build/**' -g '!**/install/**' -g '!**/log/**' -g '!**/__pycache__/**' | head -120; for f in /home/li/AGENTS.md /home/li/px4_ego/AGENTS.md /home/li/px4_ego/src/AGENTS.md /home/li/px4_ego/src/px4_ego_py/AGENTS.md; do if test -f "$f"; then cat "$f"; fi; done; ls /opt/ros
    .
    ..
    .git
    .gitignore
    .vscode
    README.md
    build
    install
    log
    mode_key.py
    src
     D src/px4_auto_takeoff_offboard/launch/auto_takeoff_offboard.launch.py
     D src/px4_auto_takeoff_offboard/package.xml
     D src/px4_auto_takeoff_offboard/px4_auto_takeoff_offboard/__init__.py
     D src/px4_auto_takeoff_offboard/px4_auto_takeoff_offboard/auto_takeoff_offboard.py
     D src/px4_auto_takeoff_offboard/resource/px4_auto_takeoff_offboard
     D src/px4_auto_takeoff_offboard/setup.cfg
     D src/px4_auto_takeoff_offboard/setup.py
     D src/px4_ego_bringup/README.md
     D src/px4_ego_bringup/launch/offboard_with_keyboard.launch.py
     D src/px4_ego_bringup/package.xml
     D src/px4_ego_bringup/px4_ego_bringup/__init__.py
     D src/px4_ego_bringup/px4_ego_bringup/mode_key.py
     D src/px4_ego_bringup/resource/px4_ego_bringup
     D src/px4_ego_bringup/setup.cfg
     D src/px4_ego_bringup/setup.py
    ?? src/build/
    ?? src/install/
    ?? src/log/
    /home/li/px4_ego/src/px4_ego_py/setup.py
    /home/li/px4_ego/src/px4_ego_py/package.xml
    /home/li/px4_ego/src/px4_ego_py/setup.cfg
    /home/li/px4_ego/src/px4_ego_py/test/test_pep257.py
    /home/li/px4_ego/src/px4_ego_py/test/test_flake8.py
    /home/li/px4_ego/src/px4_ego_py/test/test_copyright.py
    /home/li/px4_ego/.gitignore
    /home/li/px4_ego/mode_key.py
    /home/li/px4_ego/README.md
    /home/li/px4_ego/src/px4_ego_py/resource/px4_ego_py
    /home/li/px4_ego/src/px4_ego_py/px4_ego_py/__init__.py
    /home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py
    jazzy
    ✓ • 0ms

## Activity

    $ cat /home/li/px4_ego/src/px4_ego_py/{package.xml,setup.cfg,setup.py}; nl -ba /home/li/px4_ego/mode_key.py | head -170; rg -n 'logger|def cmdloop|def main|control_mode|create_timer' /home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py; rg -n 'px4_ego_bringup|px4_auto_takeoff_offboard|mode_key\.py|offboard_with_keyboard' /home/li/px4_ego /home/li/sitl_proj -g '!**/build/**' -g '!**/install/**' -g '!**/log/**' -g '!**/.git/**' | head -65; ls /home/li/ros2_px4_ws/install; ls /home/li/sitl_proj/ego_ws/install
    <?xml version="1.0"?>
    <?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?>
    <package format="3">
      <name>px4_ego_py</name>
      <version>0.0.0</version>
      <description>TODO: Package description</description>
      <maintainer email="dongnanhu6556@gmail.com">hdn</maintainer>
      <license>TODO: License declaration</license>
    
      <depend>rclpy</depend>
      <depend>px4_msgs</depend>
      <depend>quadrotor_msgs</depend>
      <depend>std_msgs</depend>
    
      <exec_depend>python3-numpy</exec_depend>
      <exec_depend>ros2launch</exec_depend>
    
      <test_depend>ament_copyright</test_depend>
      <test_depend>ament_flake8</test_depend>
      <test_depend>ament_pep257</test_depend>
      <test_depend>python3-pytest</test_depend>
    
      <export>
        <build_type>ament_python</build_type>
      </export>
    </package>
    [develop]
    script_dir=$base/lib/px4_ego_py
    [install]
    install_scripts=$base/lib/px4_ego_py
    from setuptools import find_packages, setup
    
    package_name = 'px4_ego_py'
    
    setup(
        name=package_name,
        version='0.0.0',
        packages=find_packages(exclude=['test']),
        data_files=[
            ('share/ament_index/resource_index/packages',
                ['resource/' + package_name]),
            ('share/' + package_name, ['package.xml']),
        ],
        install_requires=['setuptools'],
        zip_safe=True,
        maintainer='hdn',
        maintainer_email='dongnanhu6556@gmail.com',
        description='TODO: Package description',
        license='TODO: License declaration',
        extras_require={
            'test': [
                'pytest',
            ],
        },
        entry_points={
            'console_scripts': [
                "offboard_control_test = px4_ego_py.offboard_control_test:main",
            ],
        },
    )
         1    #!/usr/bin/env python3
         2    import rclpy
         3    from rclpy.node import Node
         4    from std_msgs.msg import String
         5
         6
         7    class KeyPublisher(Node):
         8        def __init__(self):
         9            super().__init__('key_publisher')
        10
        11            # 创建发布者
        12            self.pub = self.create_publisher(String, '/mode_key', 10)
        13            self.get_logger().info("键盘指令发布节点启动，等待输入字母...")
        14
        15        def run(self):
        16            while rclpy.ok():
        17                key = input("请输入字母并回车 >>> ").strip()
        18
        19                if not key:
        20                    continue
        21                # 发布消息
        22                msg = String()
        23                msg.data = key
        24                self.pub.publish(msg)
        25
        26                # 打印 info
        27                self.get_logger().info(f"已发布字母：{key}")
        28
        29                # 可选：对不同字母打印不同提示
        30                if key == 'm':
        31                    self.get_logger().info("manual control command sent")
        32                elif key == 't':
        33                    self.get_logger().info("takeoff command sent")
        34                elif key == 'p':
        35                    self.get_logger().info("position control command sent")
        36                elif key == 'o':
        37                    self.get_logger().info("offboard control command sent")
        38                elif key == 'l':
        39                    self.get_logger().info("land control command sent")
        40                else:
        41                    self.get_logger().info(f"unknown command: {key}")
        42
        43
        44    def main(args=None):
        45        rclpy.init(args=args)
        46        node = KeyPublisher()
        47        try:
        48            node.run()
        49        except KeyboardInterrupt:
        50            pass
        51
        52        node.destroy_node()
        53        rclpy.shutdown()
        54
        55    if __name__ == "__main__":
        56        main()
    83:        self.publisher_offboard_mode = self.create_publisher(OffboardControlMode, 'fmu/in/offboard_control_mode', qos_profile_pub)
    87:        self.control_mode = 'm'
    96:        self.timer = self.create_timer(timer_period, self.cmdloop_callback)
    143:        self.control_mode = msg.data
    160:        self.get_logger().info("Switching to offboard mode")
    169:        self.get_logger().info("Exiting OFFBOARD mode → Switching to POSITION mode")
    175:        self.get_logger().info('Arm command sent')
    180:        self.get_logger().info(f"Taking off to 1.0 meters")
    185:        self.get_logger().info("Switching to land mode")
    191:        self.get_logger().info('Disarm command sent')
    327:    def cmdloop_callback(self):
    329:        if self.control_mode == 'm':
    330:            self.get_logger().info("manual control")
    333:        if self.control_mode == 't':
    341:            self.get_logger().info("takeoff")
    344:        if self.control_mode == 'p':
    347:            self.get_logger().info("position mode")
    350:        if (self.control_mode == 'o' and not self.planning_pos_command_received):
    355:            self.get_logger().info("No command in offboard, return to position mode")
    358:        if (self.control_mode == 'o' and self.planning_pos_command_received):
    369:                        self.get_logger().info("offboard velocity")
    375:                        self.get_logger().info("hhhhh")
    378:        if self.control_mode == 'l':
    382:        if self.control_mode == 'd':
    387:def main(args=None):
    /home/li/sitl_proj/my_record/ego_sitl_rviz_debug.md:10:- **点 2D Goal 后飞机悬停。** RViz 已发出 `/goal_pose`，但控制脚本日志只收到 `t`，仍在发布起飞驻留指令。悬停后在 `mode_key.py` 输入 `o`，再用 RViz 点附近的空旷目标。闭环复测中，`t` 下 EGO 已发布轨迹、飞机仍悬停，切到 `o` 后成功跟踪约 1 m 外的目标，水平误差降到约 0.21 m。
    /home/li/sitl_proj/README_old.md:57:python3 mode_key.py
    /home/li/px4_ego/README.md:13:python3 mode_key.py
    /home/li/sitl_proj/sitl_docs/ego-planner-ros2-sim/README.md:57:python3 mode_key.py
    COLCON_IGNORE
    _local_setup_util_ps1.py
    _local_setup_util_sh.py
    local_setup.bash
    local_setup.ps1
    local_setup.sh
    local_setup.zsh
    px4_msgs
    px4_ros_com
    setup.bash
    setup.ps1
    setup.sh
    setup.zsh
    COLCON_IGNORE
    _local_setup_util_ps1.py
    _local_setup_util_sh.py
    bspline_opt
    cmake_utils
    drone_detect
    ego_planner
    local_sensing
    local_setup.bash
    local_setup.ps1
    local_setup.sh
    local_setup.zsh
    map_generator
    mockamap
    multi_map_server
    odom_visualization
    path_searching
    plan_env
    poscmd_2_odom
    pose_utils
    px4_ego_agent
    px4_msgs
    quadrotor_msgs
    setup.bash
    setup.ps1
    setup.sh
    setup.zsh
    so3_control
    so3_quadrotor_simulator
    traj_utils
    uav_utils
    waypoint_generator
    ✓ • 0ms

## Activity

    $ tail -28 /home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py; cat /home/li/px4_ego/README.md; ls -l /home/li/px4_ego/install /home/li/px4_ego/src/install; rg -n 'px4_ego_bringup|px4_auto_takeoff_offboard' /home/li/px4_ego/install/setup.* /home/li/px4_ego/src/install/setup.*
                            self.in_position_hold = True
                            # self.enter_position_mode()
                            self.hover_cmd_pub()
                            self.get_logger().info("hhhhh")
                            return
    
            if self.control_mode == 'l':
                self.land()
                return
    
            if self.control_mode == 'd':
                self.disarm()
                return
    
    
    def main(args=None):
        rclpy.init(args=args)
    
        offboard_control = OffboardControl()
    
        rclpy.spin(offboard_control)
    
        offboard_control.destroy_node()
        rclpy.shutdown()
    
    
    if __name__ == '__main__':
        main()
    # State machine for state management and ego planner trajectory command publish
    ```
    git clone https://github.com/DongnanHu6556/px4_ego.git
    cd px4_ego
    colcon build
    source install/setup.bash
    ros2 run px4_ego_py offboard_control_test
    ```
    The state machine runs in munual control at first. Then we can use keyboard to switch different states:
    
    ```
    cd px4_ego
    python3 mode_key.py
    ```
    - 't' means "takeoff"
    - 'p' means "hover at current position (position mode)"
    - 'o' means "switch to offboard mode. (If there is no trajectory command, it will return to position mode)"
    - 'l' means "land"
    - 'd' means "disarm"
    When you input 't', the drone will auto takeoff.
    <img width="1830" height="1042" alt="takeoff_screenshot" src="https://github.com/user-attachments/assets/883905a2-4168-4a9b-98cc-df09a062ec74" />
    /home/li/px4_ego/install:
    total 88
    -rw-rw-r-- 1 li li     0 Aug 17 19:51 COLCON_IGNORE
    -rw-rw-r-- 1 li li 14818 Dec 15 15:26 _local_setup_util_ps1.py
    -rw-rw-r-- 1 li li 14872 Dec 15 15:26 _local_setup_util_sh.py
    -rw-rw-r-- 1 li li  3760 Dec 15 15:26 local_setup.bash
    -rw-rw-r-- 1 li li  2045 Dec 15 15:26 local_setup.ps1
    -rw-rw-r-- 1 li li  4328 Dec 15 15:26 local_setup.sh
    -rw-rw-r-- 1 li li  4155 Dec 15 15:26 local_setup.zsh
    drwxrwxr-x 4 li li  4096 Aug 18 20:30 px4_auto_takeoff_offboard
    drwxrwxr-x 4 li li  4096 Aug 20 16:43 px4_ego_bringup
    drwxrwxr-x 4 li li  4096 Aug 20 16:06 px4_ego_keyboard_control
    drwxrwxr-x 4 li li  4096 Aug 17 19:51 px4_ego_py
    -rw-rw-r-- 1 li li  1582 Dec 15 15:26 setup.bash
    -rw-rw-r-- 1 li li  1356 Dec 15 15:26 setup.ps1
    -rw-rw-r-- 1 li li  2357 Dec 15 15:26 setup.sh
    -rw-rw-r-- 1 li li  1566 Dec 15 15:26 setup.zsh
    
    /home/li/px4_ego/src/install:
    total 84
    -rw-rw-r-- 1 li li     0 Nov 19 16:51 COLCON_IGNORE
    -rw-rw-r-- 1 li li 14818 Nov 19 16:51 _local_setup_util_ps1.py
    -rw-rw-r-- 1 li li 14872 Nov 19 16:51 _local_setup_util_sh.py
    -rw-rw-r-- 1 li li  3760 Nov 19 16:51 local_setup.bash
    -rw-rw-r-- 1 li li  2045 Nov 19 16:51 local_setup.ps1
    -rw-rw-r-- 1 li li  4332 Nov 19 16:51 local_setup.sh
    -rw-rw-r-- 1 li li  4155 Nov 19 16:51 local_setup.zsh
    drwxrwxr-x 4 li li  4096 Nov 19 16:51 px4_auto_takeoff_offboard
    drwxrwxr-x 4 li li  4096 Nov 19 16:51 px4_ego_bringup
    drwxrwxr-x 4 li li  4096 Nov 19 16:51 px4_ego_py
    -rw-rw-r-- 1 li li  1358 Nov 19 16:51 setup.bash
    -rw-rw-r-- 1 li li  1258 Nov 19 16:51 setup.ps1
    -rw-rw-r-- 1 li li  2130 Nov 19 16:51 setup.sh
    -rw-rw-r-- 1 li li  1344 Nov 19 16:51 setup.zsh
    ✗ (1) • 0ms

## Activity

    $ python3 - <<'PY'
        from pathlib import Path
        
        root = Path('/home/li/px4_ego')
        controller_path = root / 'src/px4_ego_py/px4_ego_py/offboard_control_test.py'
        source = controller_path.read_text()
        source = source.replace('import rclpy\n', '''import math
        import os
        import select
        import sys
        import termios
        import time
        import tty
        from contextlib import contextmanager
        
        import rclpy
        ''', 1)
        source = source.replace('from std_msgs.msg import String\nimport math\n', '''from std_msgs.msg import String
        from rclpy.executors import ExternalShutdownException
        
        
        MODE_KEYS = 'mtopld'
        KEY_HELP = '[m] manual   [t] takeoff   [o] offboard   [p] hold   [l] land   [d] disarm   [q] quit'
        
        
        @contextmanager
        def keyboard_input():
            """Read single keys from an interactive terminal and restore its settings on exit."""
            if not sys.stdin.isatty():
                yield None
                return
        
            fd = sys.stdin.fileno()
            original_settings = termios.tcgetattr(fd)
            try:
                tty.setcbreak(fd)
                print(KEY_HELP, flush=True)
                yield fd
            finally:
                termios.tcsetattr(fd, termios.TCSADRAIN, original_settings)
        ''', 1)
        source = source.replace("        self.control_mode = 'm'\n", """        self.control_mode = 'm'
                self.last_status = None
                self.last_status_log_time = 0.0
                offboard_log_hz = self.declare_parameter('offboard_log_hz', 2.0).value
                if not math.isfinite(offboard_log_hz) or offboard_log_hz <= 0.0:
                    raise ValueError('offboard_log_hz must be finite and greater than zero')
                self.offboard_log_interval = 1.0 / offboard_log_hz
        """, 1)
        source = source.replace('        self.planning_pos_command_received = False\n', '', 1)
        source = source.replace('        self.planning_pos_command_received = True\n', '', 1)
        source = source.replace('''    def mode_cmd_callback(self, msg):
                self.control_mode = msg.data
        ''', '''    def mode_cmd_callback(self, msg):
                self.set_control_mode(msg.data)
        
            def set_control_mode(self, key):
                if len(key) == 1 and key in MODE_KEYS:
                    self.control_mode = key
        
            def log_status(self, status, repeat_interval=None):
                now = time.monotonic()
                if status == self.last_status:
                    if repeat_interval is None or now - self.last_status_log_time < repeat_interval:
                        return
                self.get_logger().info(status)
                self.last_status = status
                self.last_status_log_time = now
        ''', 1)
        for message in (
            '        self.get_logger().info("Switching to offboard mode")\n',
            "        self.get_logger().info('Arm command sent')\n",
            '        self.get_logger().info("Switching to land mode")\n',
            "        self.get_logger().info('Disarm command sent')\n",
        ):
            assert message in source
            source = source.replace(message, '', 1)
        
        start = source.index('    def cmdloop_callback(self):')
        stop = source.index("\n\nif __name__ == '__main__':", start)
        source = source[:start] + '''    def cmdloop_callback(self):
                self.publish_offboard_control_heartbeat_signal()
                if self.control_mode == 'm':
                    self.log_status("manual control")
                    return
        
                if self.control_mode == 't':
                    if self.nav_state != VehicleStatus.NAVIGATION_STATE_OFFBOARD:
                        self.engage_offboard_mode()
                    if self.arming_state != VehicleStatus.ARMING_STATE_ARMED:
                        self.arm()
                    self.offboard_hover_des_set = False
                    self.position_msg_pub()
                    self.log_status("takeoff")
                    return
        
                if self.control_mode == 'p':
                    self.takeoff_hover_des_set = False
                    self.hover_cmd_pub()
                    self.log_status("position hold")
                    return
        
                if self.control_mode == 'o':
                    if self.latest_planning_msg is None:
                        self.takeoff_hover_des_set = False
                        self.hover_cmd_pub()
                        self.log_status("waiting for EGO trajectory, holding position")
                    elif self.nav_state != VehicleStatus.NAVIGATION_STATE_OFFBOARD:
                        self.engage_offboard_mode()
                        self.log_status("waiting for PX4 to enter Offboard")
                    else:
                        self.offboard_hover_des_set = False
                        self.takeoff_hover_des_set = False
                        self.ego_cmd_pub()
                        self.log_status("offboard velocity", self.offboard_log_interval)
                    return
        
                if self.control_mode == 'l':
                    self.land()
                    if self.nav_state == VehicleStatus.NAVIGATION_STATE_AUTO_LAND:
                        self.log_status("landing")
                    else:
                        self.log_status("landing requested")
                    return
        
                if self.control_mode == 'd':
                    self.disarm()
                    self.log_status("disarm requested")
        
        
        def main(args=None):
            rclpy.init(args=args)
            offboard_control = None
            try:
                offboard_control = OffboardControl()
                with keyboard_input() as keyboard:
                    if keyboard is None:
                        rclpy.spin(offboard_control)
                        return
        
                    while rclpy.ok():
                        rclpy.spin_once(offboard_control)
                        if not select.select([keyboard], [], [], 0)[0]:
                            continue
        
                        key = os.read(keyboard, 64)
                        if key == b'q' or not key:
                            break
                        # Ignore escape sequences and input pasted as a batch.
                        if len(key) == 1:
                            offboard_control.set_control_mode(key.decode('ascii', errors='ignore'))
            except (KeyboardInterrupt, ExternalShutdownException):
                pass
            finally:
                if offboard_control is not None:
                    offboard_control.destroy_node()
                rclpy.try_shutdown()
        ''' + source[stop:]
        controller_path.write_text(source)
        
        readme_path = root / 'README.md'
        readme = readme_path.read_text()
        start = readme.index('The state machine runs')
        stop = readme.index('<img ', start)
        readme = readme[:start] + '''The controller starts in manual mode and prints the keyboard shortcuts once.
        Press a key in the same terminal.
        
        - `m` selects manual control in the keyboard interface.
        - `t` requests Offboard and arming, then sends the takeoff setpoint.
        - `p` holds the current position.
        - `o` follows the EGO trajectory when it is available and PX4 has entered Offboard.
        - `l` requests landing.
        - `d` requests disarming.
        - `q` exits the controller. Use `l` first if you want it to command a landing.
        
        The native ROS 2 `offboard velocity` log prints at 2 Hz while tracking. Set the
        rate at startup with `--ros-args -p offboard_log_hz:=5.0`.
        
        ''' + readme[stop:]
        readme_path.write_text(readme)
        PY
        git -C /home/li/px4_ego diff --check
    ✓ • 0ms

## Activity

    $ source /opt/ros/jazzy/setup.bash && source /home/li/ros2_px4_ws/install/local_setup.bash && source /home/li/sitl_proj/ego_ws/install/quadrotor_msgs/share/quadrotor_msgs/local_setup.bash && colcon list --base-paths src && colcon build --base-paths src --packages-select px4_ego_py
    px4_ego_py    src/px4_ego_py    (ros.ament_python)
    Starting >>> px4_ego_py
    Finished <<< px4_ego_py [0.87s]
    
    Summary: 1 package finished [0.97s]
    ✓ • 1.36s

## Assistant

单终端版本已经构建成功。剩余的 `px4_ego_py` 的 `package.xml` 和 `setup.cfg` 都没有引用被删掉的两个包。我接下来会在隔离的 ROS 域里验证按键、日志和退出流程。

## Activity

    $ source /home/li/px4_ego/install/setup.bash && export ROS_DOMAIN_ID=187 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST && export ROS_LOG_DIR="$(mktemp -d /tmp/px4-ego-logs.XXXXXX)" && /usr/bin/python3 - <<'PY'
        import errno
        import os
        import pty
        import re
        import select
        import subprocess
        import termios
        import time
        
        import rclpy
        from px4_msgs.msg import VehicleStatus
        from quadrotor_msgs.msg import PositionCommand
        
        rclpy.init()
        node = rclpy.create_node('offboard_terminal_smoke_test')
        status_pub = node.create_publisher(VehicleStatus, '/fmu/out/vehicle_status_v1', 10)
        command_pub = node.create_publisher(PositionCommand, '/drone_0_planning/pos_cmd', 10)
        master, slave = pty.openpty()
        before = termios.tcgetattr(slave)
        output = b''
        process = subprocess.Popen(
            ['ros2', 'run', 'px4_ego_py', 'offboard_control_test',
             '--ros-args', '-p', 'offboard_log_hz:=5.0'],
            stdin=slave, stdout=slave, stderr=slave
        )
        
        def collect(duration, publish=None):
            global output
            deadline = time.monotonic() + duration
            while time.monotonic() < deadline:
                if publish is not None:
                    publish()
                if select.select([master], [], [], 0.03)[0]:
                    try:
                        output += os.read(master, 16384)
                    except OSError as error:
                        if error.errno == errno.EIO:
                            return
                        raise
        
        def expect(needle, count):
            assert output.count(needle) == count, output.decode(errors='replace')
        
        try:
            collect(2.0)
            os.write(master, b't')
            collect(0.3)
            os.write(master, b't')
            collect(0.2)
            os.write(master, b'o')
            collect(0.35)
            status = VehicleStatus()
            status.nav_state = VehicleStatus.NAVIGATION_STATE_OFFBOARD
            status.arming_state = VehicleStatus.ARMING_STATE_ARMED
            command = PositionCommand()
        
            def publish_tracking_inputs():
                status_pub.publish(status)
                command_pub.publish(command)
        
            collect(1.25, publish_tracking_inputs)
            os.write(master, b'l')
            collect(0.3)
            status.nav_state = VehicleStatus.NAVIGATION_STATE_AUTO_LAND
            collect(0.4, lambda: status_pub.publish(status))
            os.write(master, b'q')
            process.wait(timeout=5)
            collect(0.1)
        
            assert process.returncode == 0, process.returncode
            assert termios.tcgetattr(slave) == before
            expect(b'[t] takeoff', 1)
            expect(b': takeoff', 1)
            expect(b': waiting for EGO trajectory, holding position', 1)
            expect(b': landing requested', 1)
            expect(b': landing\r\n', 1)
            matches = re.findall(
                rb'\[INFO\] \[(\d+\.\d+)\] \[ego_pos_command_publisher\]: offboard velocity',
                output,
            )
            assert 4 <= len(matches) <= 8, output.decode(errors='replace')
            intervals = [float(right) - float(left) for left, right in zip(matches, matches[1:])]
            assert all(0.18 < interval < 0.35 for interval in intervals), intervals
            print(output.decode(errors='replace').strip())
            print('Observed offboard log intervals:', [round(interval, 3) for interval in intervals])
            print('Single-key input accepted, terminal settings restored.')
        finally:
            if process.poll() is None:
                process.terminate()
                process.wait(timeout=5)
            os.close(master)
            os.close(slave)
            node.destroy_node()
            rclpy.shutdown()
        PY
    Traceback (most recent call last):
      File "<stdin>", line 76, in <module>
      File "<stdin>", line 42, in expect
    AssertionError: /opt/ros/jazzy/lib/python3.12/site-packages/rclpy/qos.py:169: UserWarning: A zero depth with KEEP_LAST doesn't make sense; no data could be stored. This will be interpreted as SYSTEM_DEFAULT
      warnings.warn(
    [m] manual   [t] takeoff   [o] offboard   [p] hold   [l] land   [d] disarm   [q] quit
    [INFO] [1797321819.559160230] [ego_pos_command_publisher]: manual control
    [INFO] [1797321821.063868683] [ego_pos_command_publisher]: takeoff
    [INFO] [1797321821.583411939] [ego_pos_command_publisher]: waiting for EGO trajectory, holding position
    [INFO] [1797321821.924175715] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321822.144195821] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321822.363861166] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321822.583822726] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321822.803886736] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321823.023544241] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321823.203642323] [ego_pos_command_publisher]: landing requested
    [INFO] [1797321823.523879296] [ego_pos_command_publisher]: landing
    
    ✗ (1) • 5.84s

## Activity

    $ git diff --check; git diff -- src/px4_ego_py/px4_ego_py/offboard_control_test.py | tail -140; source ./install/setup.bash && ros2 pkg prefix px4_ego_py && ros2 pkg prefix px4_ego_bringup; rg -n 'def keyboard_input|offboard_log_hz|def cmdloop_callback|def main' src/px4_ego_py/px4_ego_py/offboard_control_test.py
    @@ -172,7 +218,6 @@ class OffboardControl(Node):
             """Send an arm command to the vehicle."""
             self.publish_vehicle_command(
                 VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM, param1=1.0)
    -        self.get_logger().info('Arm command sent')
    
         def takeoff(self):
             """Takeoff to a specified altitude (default 1m)."""
    @@ -182,13 +227,11 @@ class OffboardControl(Node):
         def land(self):
             """Switch to land mode."""
             self.publish_vehicle_command(VehicleCommand.VEHICLE_CMD_NAV_LAND)
    -        self.get_logger().info("Switching to land mode")
    
         def disarm(self):
             """Send a disarm command to the vehicle."""
             self.publish_vehicle_command(
                 VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM, param1=0.0)
    -        self.get_logger().info('Disarm command sent')
    
         def publish_vehicle_command(self, command, **params) -> None:
             """Publish a vehicle command."""
    @@ -327,72 +370,80 @@ class OffboardControl(Node):
         def cmdloop_callback(self):
             self.publish_offboard_control_heartbeat_signal()
             if self.control_mode == 'm':
    -            self.get_logger().info("manual control")
    +            self.log_status("manual control")
                 return
    
             if self.control_mode == 't':
                 if self.nav_state != VehicleStatus.NAVIGATION_STATE_OFFBOARD:
    -                # self.publish_offboard_control_heartbeat_signal()
                     self.engage_offboard_mode()
                 if self.arming_state != VehicleStatus.ARMING_STATE_ARMED:
                     self.arm()
                 self.offboard_hover_des_set = False
                 self.position_msg_pub()
    -            self.get_logger().info("takeoff")
    +            self.log_status("takeoff")
                 return
    
             if self.control_mode == 'p':
                 self.takeoff_hover_des_set = False
                 self.hover_cmd_pub()
    -            self.get_logger().info("position mode")
    +            self.log_status("position hold")
                 return
    
    -        if (self.control_mode == 'o' and not self.planning_pos_command_received):
    -            self.in_position_hold = True
    -            # self.enter_position_mode()
    -            self.takeoff_hover_des_set = False
    -            self.hover_cmd_pub()
    -            self.get_logger().info("No command in offboard, return to position mode")
    +        if self.control_mode == 'o':
    +            if self.latest_planning_msg is None:
    +                self.takeoff_hover_des_set = False
    +                self.hover_cmd_pub()
    +                self.log_status("waiting for EGO trajectory, holding position")
    +            elif self.nav_state != VehicleStatus.NAVIGATION_STATE_OFFBOARD:
    +                self.engage_offboard_mode()
    +                self.log_status("waiting for PX4 to enter Offboard")
    +            else:
    +                self.offboard_hover_des_set = False
    +                self.takeoff_hover_des_set = False
    +                self.ego_cmd_pub()
    +                self.log_status("offboard velocity", self.offboard_log_interval)
                 return
    
    -        if (self.control_mode == 'o' and self.planning_pos_command_received):
    -            if self.nav_state != VehicleStatus.NAVIGATION_STATE_OFFBOARD:
    -                # self.publish_offboard_control_heartbeat_signal()
    -                self.engage_offboard_mode()
    -            if (self.nav_state == VehicleStatus.NAVIGATION_STATE_OFFBOARD):
    -                    # self.rate_setpoint_msg_pub()
    -                    # self.position_msg_pub()
    -                    if self.latest_planning_msg is not None:
    -                        self.offboard_hover_des_set = False
    -                        self.takeoff_hover_des_set = False
    -                        self.ego_cmd_pub()
    -                        self.get_logger().info("offboard velocity")
    -                        return
    -                    else:
    -                        self.in_position_hold = True
    -                        # self.enter_position_mode()
    -                        self.hover_cmd_pub()
    -                        self.get_logger().info("hhhhh")
    -                        return
    -
             if self.control_mode == 'l':
                 self.land()
    +            if self.nav_state == VehicleStatus.NAVIGATION_STATE_AUTO_LAND:
    +                self.log_status("landing")
    +            else:
    +                self.log_status("landing requested")
                 return
    -
    +
             if self.control_mode == 'd':
                 self.disarm()
    -            return
    +            self.log_status("disarm requested")
    
    
     def main(args=None):
         rclpy.init(args=args)
    +    offboard_control = None
    +    try:
    +        offboard_control = OffboardControl()
    +        with keyboard_input() as keyboard:
    +            if keyboard is None:
    +                rclpy.spin(offboard_control)
    +                return
    
    -    offboard_control = OffboardControl()
    -
    -    rclpy.spin(offboard_control)
    +            while rclpy.ok():
    +                rclpy.spin_once(offboard_control)
    +                if not select.select([keyboard], [], [], 0)[0]:
    +                    continue
    
    -    offboard_control.destroy_node()
    -    rclpy.shutdown()
    +                key = os.read(keyboard, 64)
    +                if key == b'q' or not key:
    +                    break
    +                # Ignore escape sequences and input pasted as a batch.
    +                if len(key) == 1:
    +                    offboard_control.set_control_mode(key.decode('ascii', errors='ignore'))
    +    except (KeyboardInterrupt, ExternalShutdownException):
    +        pass
    +    finally:
    +        if offboard_control is not None:
    +            offboard_control.destroy_node()
    +        rclpy.try_shutdown()
    
    
     if __name__ == '__main__':
    /home/li/px4_ego/install/px4_ego_py
    /home/li/px4_ego/install/px4_ego_bringup
    59:def keyboard_input():
    120:        offboard_log_hz = self.declare_parameter('offboard_log_hz', 2.0).value
    121:        if not math.isfinite(offboard_log_hz) or offboard_log_hz <= 0.0:
    122:            raise ValueError('offboard_log_hz must be finite and greater than zero')
    123:        self.offboard_log_interval = 1.0 / offboard_log_hz
    370:    def cmdloop_callback(self):
    420:def main(args=None):
    ✓ • 502ms

## Activity

    $ python3 - <<'PY'
        from pathlib import Path
        
        path = Path('/home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py')
        source = path.read_text()
        source = source.replace('        self.last_status_log_time = 0.0', '        self.next_status_log_time = 0.0')
        source = source.replace('''        if status == self.last_status:
                    if repeat_interval is None or now - self.last_status_log_time < repeat_interval:
                        return
                self.get_logger().info(status)
                self.last_status = status
                self.last_status_log_time = now
        ''', '''        status_changed = status != self.last_status
                if not status_changed and (repeat_interval is None or now < self.next_status_log_time):
                    return
        
                self.get_logger().info(status)
                self.last_status = status
                if repeat_interval is not None:
                    if status_changed:
                        self.next_status_log_time = now + repeat_interval
                    else:
                        self.next_status_log_time += repeat_interval
                        if self.next_status_log_time <= now:
                            self.next_status_log_time = now + repeat_interval
        ''')
        source = source.replace('''    try:
                offboard_control = OffboardControl()
                with keyboard_input() as keyboard:
                    if keyboard is None:
        ''', '''    try:
                with keyboard_input() as keyboard:
                    offboard_control = OffboardControl()
                    if keyboard is None:
        ''')
        path.write_text(source)
        PY
        git diff --check && source /opt/ros/jazzy/setup.bash && source /home/li/ros2_px4_ws/install/local_setup.bash && source /home/li/sitl_proj/ego_ws/install/quadrotor_msgs/share/quadrotor_msgs/local_setup.bash && colcon build --base-paths src --packages-select px4_ego_py
    Starting >>> px4_ego_py
    Finished <<< px4_ego_py [0.88s]
    
    Summary: 1 package finished [0.99s]
    ✓ • 1.24s

## Activity

    $ source /home/li/px4_ego/install/setup.bash && export ROS_DOMAIN_ID=187 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST RCUTILS_COLORIZED_OUTPUT=0 && export ROS_LOG_DIR="$(mktemp -d /tmp/px4-ego-logs.XXXXXX)" && /usr/bin/python3 - <<'PY'
        import os
        import pty
        import re
        import select
        import subprocess
        import termios
        import time
        
        import rclpy
        from px4_msgs.msg import VehicleStatus
        from quadrotor_msgs.msg import PositionCommand
        
        rclpy.init()
        node = rclpy.create_node('offboard_terminal_smoke_test')
        status_pub = node.create_publisher(VehicleStatus, '/fmu/out/vehicle_status_v1', 10)
        command_pub = node.create_publisher(PositionCommand, '/drone_0_planning/pos_cmd', 10)
        master, slave = pty.openpty()
        settings = termios.tcgetattr(slave)
        output = bytearray()
        process = subprocess.Popen(
            ['ros2', 'run', 'px4_ego_py', 'offboard_control_test',
             '--ros-args', '-p', 'offboard_log_hz:=5.0'],
            stdin=slave, stdout=slave, stderr=slave,
        )
        
        def collect(duration, publish=None):
            until = time.monotonic() + duration
            while time.monotonic() < until:
                if publish is not None:
                    publish()
                if select.select([master], [], [], 0.03)[0]:
                    output.extend(os.read(master, 16384))
        
        def key(value, duration):
            os.write(master, value)
            collect(duration)
        
        try:
            collect(1.8)
            key(b't', 0.3)
            key(b't', 0.2)
            key(b'o', 0.3)
            status = VehicleStatus()
            status.nav_state = VehicleStatus.NAVIGATION_STATE_OFFBOARD
            status.arming_state = VehicleStatus.ARMING_STATE_ARMED
            position_command = PositionCommand()
        
            def publish_tracking_inputs():
                status_pub.publish(status)
                command_pub.publish(position_command)
        
            collect(1.4, publish_tracking_inputs)
            key(b'l', 0.25)
            status.nav_state = VehicleStatus.NAVIGATION_STATE_AUTO_LAND
            collect(0.35, lambda: status_pub.publish(status))
            key(b'q', 0.1)
            process.wait(timeout=5)
        
            logs = output.decode()
            assert logs.startswith('[m] manual   [t] takeoff'), logs
            for status_log in ('takeoff', 'waiting for EGO trajectory, holding position',
                               'landing requested', 'landing'):
                assert logs.count(': ' + status_log + '\r\n') == 1, logs
            stamps = [float(stamp) for stamp in re.findall(
                r'\[INFO\] \[(\d+\.\d+)\] \[ego_pos_command_publisher\]: offboard velocity', logs)]
            assert 5 <= len(stamps) <= 8, logs
            intervals = [right - left for left, right in zip(stamps, stamps[1:])]
            assert all(0.16 < interval < 0.24 for interval in intervals), intervals
            assert process.returncode == 0 and termios.tcgetattr(slave) == settings
            print(logs.strip())
            print('Offboard intervals:', [round(interval, 3) for interval in intervals])
            print('Keyboard input and terminal restoration passed.')
        finally:
            if process.poll() is None:
                process.terminate()
                process.wait(timeout=5)
            os.close(master)
            os.close(slave)
            node.destroy_node()
            rclpy.shutdown()
        PY
    [m] manual   [t] takeoff   [o] offboard   [p] hold   [l] land   [d] disarm   [q] quit
    /opt/ros/jazzy/lib/python3.12/site-packages/rclpy/qos.py:169: UserWarning: A zero depth with KEEP_LAST doesn't make sense; no data could be stored. This will be interpreted as SYSTEM_DEFAULT
      warnings.warn(
    [INFO] [1797321872.316684114] [ego_pos_command_publisher]: manual control
    [INFO] [1797321873.622073473] [ego_pos_command_publisher]: takeoff
    [INFO] [1797321874.141859573] [ego_pos_command_publisher]: waiting for EGO trajectory, holding position
    [INFO] [1797321874.422289473] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321874.642150610] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321874.842395594] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321875.042141064] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321875.242569040] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321875.442378472] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321875.642170867] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321875.842257905] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797321875.862564595] [ego_pos_command_publisher]: landing requested
    [INFO] [1797321876.121908016] [ego_pos_command_publisher]: landing
    Offboard intervals: [0.22, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2]
    Keyboard input and terminal restoration passed.
    ✓ • 5.46s

## Assistant

已实现并重建 `px4_ego_py`。现在一个终端就能控制，直接按 `t` 起飞、`o` 跟踪轨迹、`l` 降落，无需回车，也无需单独运行键盘脚本。

```bash
cd ~/px4_ego
source install/setup.bash
ros2 run px4_ego_py offboard_control_test
```

按键说明启动时显示一次，状态变化时追加一条原生 ROS 2 日志。跟踪期间保留 `[INFO] [时间戳] [ego_pos_command_publisher]: offboard velocity`，默认 **2 Hz**。在命令末尾加 `--ros-args -p offboard_log_hz:=5.0` 可调到 **5 Hz**。飞控指令发布仍为 **50 Hz**。

你删掉的 `px4_ego_bringup` 和 `px4_auto_takeoff_offboard` **不影响现有 `px4_ego_py` 的 `package.xml` 和 `setup.cfg`**。两个文件都没有引用这两个包，构建也已通过。旧 `install/` 还有历史产物，所以 `ros2 pkg prefix` 仍可能查到已删除的包。

已在隔离 ROS 域里验证按键、状态日志、约 5 Hz 的刷新和退出后终端恢复。本次未重跑 Gazebo 飞行。 [控制节点](/home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py:59) · [使用说明](/home/li/px4_ego/README.md:9)

## User

li@li:~/px4_ego$ ros2 run px4_ego_py offboard_control_test 
[m] manual   [t] takeoff   [o] offboard   [p] hold   [l] land   [d] disarm   [q] quit
/opt/ros/jazzy/lib/python3.12/site-packages/rclpy/qos.py:169: UserWarning: A zero depth with KEEP_LAST doesn't make sense; no data could be stored. This will be interpreted as SYSTEM_DEFAULT
  warnings.warn(
[INFO] [1797322024.612956064] [ego_pos_command_publisher]: manual control

为啥会这样

## Assistant

按键提示和 `manual control` 都是正常的启动输出。中间那条警告来自控制节点的 QoS 配置，我会核对 Jazzy 实际采用的队列深度，再把它显式写进配置。

## Activity

    Searched the web for ROS 2 Jazzy rclpy QoS KEEP_LAST depth 10 system default QoS settings

## Activity

    $ source /home/li/px4_ego/install/setup.bash && export ROS_DOMAIN_ID=186 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST && export ROS_LOG_DIR="$(mktemp -d /tmp/px4-qos-logs.XXXXXX)" && /usr/bin/python3 - <<'PY'
        import rclpy
        from px4_ego_py.offboard_control_test import OffboardControl
        rclpy.init()
        node = OffboardControl()
        for topic in ('/fmu/in/trajectory_setpoint', '/drone_0_planning/pos_cmd', '/mode_key'):
            for endpoint in node.get_publishers_info_by_topic(topic) + node.get_subscriptions_info_by_topic(topic):
                print(topic, endpoint.qos_profile)
        node.destroy_node()
        rclpy.shutdown()
        PY
        rg -n 'depth=0|QoSProfile' src/px4_ego_py/px4_ego_py/offboard_control_test.py
    /opt/ros/jazzy/lib/python3.12/site-packages/rclpy/qos.py:169: UserWarning: A zero depth with KEEP_LAST doesn't make sense; no data could be stored. This will be interpreted as SYSTEM_DEFAULT
      warnings.warn(
    /fmu/in/trajectory_setpoint QoSProfile(history=3, depth=0, reliability=2, durability=1, lifespan=Infinite, deadline=Infinite, liveliness=1, liveliness_lease_duration=Infinite, avoid_ros_namespace_conventions=False)
    /drone_0_planning/pos_cmd QoSProfile(history=3, depth=0, reliability=2, durability=2, lifespan=Infinite, deadline=Infinite, liveliness=1, liveliness_lease_duration=Infinite, avoid_ros_namespace_conventions=False)
    /mode_key QoSProfile(history=3, depth=0, reliability=2, durability=2, lifespan=Infinite, deadline=Infinite, liveliness=1, liveliness_lease_duration=Infinite, avoid_ros_namespace_conventions=False)
    47:from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSHistoryPolicy, QoSDurabilityPolicy
    81:        qos_profile_pub = QoSProfile(
    85:            depth=0
    87:        qos_profile_sub = QoSProfile(
    91:            depth=0
    ✓ • 650ms

## Activity

    $ python3 - <<'PY'
        from pathlib import Path
        file = Path('src/px4_ego_py/px4_ego_py/offboard_control_test.py')
        source = file.read_text()
        assert source.count('depth=0') == 2
        file.write_text(source.replace('depth=0', 'depth=10'))
        PY
        git diff --check && source /opt/ros/jazzy/setup.bash && source /home/li/ros2_px4_ws/install/local_setup.bash && source /home/li/sitl_proj/ego_ws/install/quadrotor_msgs/share/quadrotor_msgs/local_setup.bash && colcon build --base-paths src --packages-select px4_ego_py
    Starting >>> px4_ego_py
    Finished <<< px4_ego_py [1.07s]
    
    Summary: 1 package finished [1.20s]
    ✓ • 1.46s

## Activity

    $ source /home/li/px4_ego/install/setup.bash && export ROS_DOMAIN_ID=186 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST RCUTILS_COLORIZED_OUTPUT=0 && export ROS_LOG_DIR="$(mktemp -d /tmp/px4-qos-logs.XXXXXX)" && /usr/bin/python3 - <<'PY'
        import os
        import pty
        import select
        import subprocess
        import time
        
        import rclpy
        from rclpy.qos import QoSHistoryPolicy
        
        rclpy.init()
        observer = rclpy.create_node('qos_startup_check')
        master, slave = pty.openpty()
        child = subprocess.Popen(['ros2', 'run', 'px4_ego_py', 'offboard_control_test'],
                                 stdin=slave, stdout=slave, stderr=slave)
        try:
            output = b''
            deadline = time.monotonic() + 4
            while b': manual control' not in output and time.monotonic() < deadline:
                if select.select([master], [], [], 0.1)[0]:
                    output += os.read(master, 4096)
            assert b'[t] takeoff' in output and b': manual control' in output, output
            assert b'UserWarning' not in output, output
            for getter, topic in (
                (observer.get_publishers_info_by_topic, '/fmu/in/trajectory_setpoint'),
                (observer.get_subscriptions_info_by_topic, '/drone_0_planning/pos_cmd'),
            ):
                while not (endpoints := getter(topic)) and time.monotonic() < deadline:
                    time.sleep(0.05)
                assert len(endpoints) == 1, (topic, endpoints)
                qos = endpoints[0].qos_profile
                assert qos.history == QoSHistoryPolicy.KEEP_LAST and qos.depth == 10, qos
                print(topic, 'KEEP_LAST(10)')
            os.write(master, b'q')
            assert child.wait(timeout=4) == 0
            print(output.decode().strip())
        finally:
            if child.poll() is None:
                child.terminate()
                child.wait(timeout=4)
            os.close(master)
            os.close(slave)
            observer.destroy_node()
            rclpy.shutdown()
        PY
    Traceback (most recent call last):
      File "<stdin>", line 31, in <module>
    AssertionError: QoSProfile(history=3, depth=0, reliability=2, durability=1, lifespan=Infinite, deadline=Infinite, liveliness=1, liveliness_lease_duration=Infinite, avoid_ros_namespace_conventions=False)
    ✗ (1) • 1.02s

## Activity

    $ source /home/li/px4_ego/install/setup.bash && export ROS_DOMAIN_ID=186 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST RCUTILS_COLORIZED_OUTPUT=0 && export ROS_LOG_DIR="$(mktemp -d /tmp/px4-qos-logs.XXXXXX)" && PYTHONWARNINGS=error::UserWarning /usr/bin/python3 - <<'PY'
        import os
        import pty
        import select
        import subprocess
        import time
        
        import rclpy
        from px4_ego_py.offboard_control_test import OffboardControl
        
        rclpy.init()
        node = OffboardControl()
        for endpoint in (node.publisher_trajectory, node.planning_pos_cmd_sub):
            with endpoint.handle as handle:
                qos = handle.get_actual_qos()
            assert qos['history'] == 1 and qos['depth'] == 10, qos
            print(endpoint.topic_name, 'KEEP_LAST(10)')
        node.destroy_node()
        rclpy.shutdown()
        
        master, slave = pty.openpty()
        child = subprocess.Popen(['ros2', 'run', 'px4_ego_py', 'offboard_control_test'],
                                 stdin=slave, stdout=slave, stderr=slave)
        try:
            output = b''
            deadline = time.monotonic() + 4
            while b': manual control' not in output and time.monotonic() < deadline:
                if select.select([master], [], [], 0.1)[0]:
                    output += os.read(master, 4096)
            assert b'[t] takeoff' in output and b': manual control' in output, output
            assert b'UserWarning' not in output, output
            os.write(master, b'q')
            assert child.wait(timeout=4) == 0
            print(output.decode().strip())
        finally:
            if child.poll() is None:
                child.terminate()
                child.wait(timeout=4)
            os.close(master)
            os.close(slave)
        PY
    Traceback (most recent call last):
      File "<stdin>", line 14, in <module>
    AttributeError: 'NoneType' object has no attribute 'get_actual_qos'
    ✗ (1) • 604ms

## Activity

    $ source /home/li/px4_ego/install/setup.bash && export ROS_DOMAIN_ID=186 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST RCUTILS_COLORIZED_OUTPUT=0 && export ROS_LOG_DIR="$(mktemp -d /tmp/px4-qos-logs.XXXXXX)" && PYTHONWARNINGS=error::UserWarning /usr/bin/python3 - <<'PY'
        import os
        import pty
        import select
        import subprocess
        import time
        
        import rclpy
        from px4_ego_py.offboard_control_test import OffboardControl
        
        rclpy.init()
        node = OffboardControl()
        for endpoint in (node.publisher_trajectory, node.planning_pos_cmd_sub):
            with endpoint.handle:
                qos = endpoint.handle.get_actual_qos()
            assert qos['history'] == 1 and qos['depth'] == 10, qos
            print('Actual QoS: KEEP_LAST(10)')
        node.destroy_node()
        rclpy.shutdown()
        
        master, slave = pty.openpty()
        child = subprocess.Popen(['ros2', 'run', 'px4_ego_py', 'offboard_control_test'],
                                 stdin=slave, stdout=slave, stderr=slave)
        try:
            output = b''
            deadline = time.monotonic() + 4
            while b': manual control' not in output and time.monotonic() < deadline:
                if select.select([master], [], [], 0.1)[0]:
                    output += os.read(master, 4096)
            assert b'[t] takeoff' in output and b': manual control' in output, output
            assert b'UserWarning' not in output, output
            os.write(master, b'q')
            assert child.wait(timeout=4) == 0
            print(output.decode().strip())
        finally:
            if child.poll() is None:
                child.terminate()
                child.wait(timeout=4)
            os.close(master)
            os.close(slave)
        PY
    Traceback (most recent call last):
      File "<stdin>", line 14, in <module>
    AttributeError: 'rclpy._rclpy_pybind11.Publisher' object has no attribute 'get_actual_qos'
    ✗ (1) • 602ms

## Activity

    $ source /home/li/px4_ego/install/setup.bash && export ROS_DOMAIN_ID=186 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST RCUTILS_COLORIZED_OUTPUT=0 && export ROS_LOG_DIR="$(mktemp -d /tmp/px4-qos-logs.XXXXXX)" && PYTHONWARNINGS=error::UserWarning /usr/bin/python3 - <<'PY'
        import os
        import pty
        import select
        import subprocess
        import time
        
        master, slave = pty.openpty()
        child = subprocess.Popen(['ros2', 'run', 'px4_ego_py', 'offboard_control_test'],
                                 stdin=slave, stdout=slave, stderr=slave)
        output = bytearray()
        
        def wait_for(message):
            deadline = time.monotonic() + 4
            while message not in output and time.monotonic() < deadline:
                if select.select([master], [], [], 0.1)[0]:
                    output.extend(os.read(master, 4096))
            assert message in output, output.decode()
        
        try:
            wait_for(b': manual control')
            os.write(master, b'o')
            wait_for(b': waiting for EGO trajectory, holding position')
            assert b'[t] takeoff' in output and b'UserWarning' not in output, output.decode()
            os.write(master, b'q')
            assert child.wait(timeout=4) == 0
            print(output.decode().strip())
        finally:
            if child.poll() is None:
                child.terminate()
                child.wait(timeout=4)
            os.close(master)
            os.close(slave)
        PY
    [m] manual   [t] takeoff   [o] offboard   [p] hold   [l] land   [d] disarm   [q] quit
    [INFO] [1797322135.585165968] [ego_pos_command_publisher]: manual control
    [INFO] [1797322135.609484499] [ego_pos_command_publisher]: waiting for EGO trajectory, holding position
    ✓ • 882ms

## Assistant

第一行是按键提示，最后的 `manual control` 表示节点已启动，正在等待按键。中间的警告来自原有的 ROS 2 QoS 配置。发布和订阅都配置了 `KEEP_LAST`，却把队列深度设为 `0`，所以 Jazzy 发出警告并回退到中间件默认设置。 [ROS 2 Jazzy QoS 文档](https://docs.ros.org/en/jazzy/Concepts/Intermediate/About-Quality-of-Service-Settings.html)

我已把两处队列深度改成 `10` 并重建。用原命令复测，按键提示和 INFO 日志都正常，警告已消失。退出当前进程后，重新运行同一条命令即可。 [控制节点 QoS 配置](/home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py:80)

## User

li@li:~/px4_ego$ ros2 run px4_ego_py offboard_control_test 
[m] manual   [t] takeoff   [o] offboard   [p] hold   [l] land   [d] disarm   [q] quit
[INFO] [1797322231.512687927] [ego_pos_command_publisher]: manual control
[INFO] [1797322244.997695662] [ego_pos_command_publisher]: takeoff
[INFO] [1797322322.658052938] [ego_pos_command_publisher]: waiting for EGO trajectory, holding position
[INFO] [1797322327.977245597] [ego_pos_command_publisher]: landing requested
[INFO] [1797322328.017158992] [ego_pos_command_publisher]: landing
[INFO] [1797322333.818033093] [ego_pos_command_publisher]: landing requested
[INFO] [1797322334.017967867] [ego_pos_command_publisher]: landing
[INFO] [1797322341.477769410] [ego_pos_command_publisher]: takeoff
状态信息时间戳为啥没有新的弹出啊，hz不是2吗？

## Assistant

**2 Hz 只用于实际跟踪轨迹时的 `offboard velocity` 日志。** `takeoff`、`landing` 和 `waiting for EGO trajectory` 都是在状态变化时打印一次，所以停留在同一个状态时，终端不会出现新时间戳。控制循环仍以 50 Hz 运行。

这次按 `o` 后出现了 `waiting for EGO trajectory, holding position`，说明控制节点当时还没收到 `/drone_0_planning/pos_cmd`。起飞悬停后，按 `o`，再用 RViz 的 **2D Goal Pose** 给一个可达目标。控制节点收到轨迹且 PX4 确认处于 Offboard 后，就会开始打印 `offboard velocity`，默认约每 **0.5 秒**一条，每条都有新的时间戳。

## User

检查并分析日志。我刚进行了两次测试，一次没有发送o，riviz中设置2d goal 他没有飞行，另一次发送了o，能够收到planner发送的命令，但是飞行的过程中装到了柱子

## Assistant

我会按两次测试的时间顺序对照控制节点、EGO-Planner 和 PX4 的日志，确认第一次停在哪个状态，并定位第二次撞柱前的规划和控制情况。

## Activity

    $ date -Ins; ls -lt /home/li/.ros/log | head -55; ls -lt /home/li/sitl_proj/my_record; ls -lt /home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/log | head -25; ls -lt /home/li/px4_ego | head -20; ps -eo pid,comm,args | rg 'ego_planner|traj_server|offboard_control_test|px4_sitl|ros2 bag' | cut -c1-270
    2026-12-15T16:17:53,301151734+08:00
    total 515456
    -rw-rw-r-- 1 li li    14069 Dec 15 16:15 mavros_node_56480_1797322469350.log
    -rw-rw-r-- 1 li li      391 Dec 15 16:15 parameter_bridge_56333_1797322469030.log
    -rw-rw-r-- 1 li li     4018 Dec 15 16:15 python3_57150_1797322476276.log
    -rw-rw-r-- 1 li li      782 Dec 15 16:15 rviz2_57749_1797322516735.log
    -rw-rw-r-- 1 li li   332071 Dec 15 16:15 ego_planner_node_57505_1797322500930.log
    -rw-rw-r-- 1 li li      411 Dec 15 16:15 static_transform_publisher_57506_1797322500876.log
    -rw-rw-r-- 1 li li      416 Dec 15 16:15 static_transform_publisher_57507_1797322500881.log
    -rw-rw-r-- 1 li li      146 Dec 15 16:15 traj_server_57508_1797322500936.log
    drwxrwxr-x 2 li li     4096 Dec 15 16:15 2026-12-15-16-15-16-570195-li-57746
    lrwxrwxrwx 1 li li       53 Dec 15 16:15 latest -> /home/li/.ros/log/2026-12-15-16-15-16-570195-li-57746
    drwxrwxr-x 2 li li     4096 Dec 15 16:15 2026-12-15-16-15-00-796998-li-57502
    -rw-rw-r-- 1 li li        0 Dec 15 16:14 python3_56334_1797322469357.log
    drwxrwxr-x 2 li li     4096 Dec 15 16:14 2026-12-15-16-14-29-202009-li-56330
    drwxrwxr-x 2 li li     4096 Dec 15 16:14 2026-12-15-16-14-28-950116-li-56325
    -rw-rw-r-- 1 li li   123258 Dec 15 16:14 mavros_node_52934_1797322238464.log
    -rw-rw-r-- 1 li li      391 Dec 15 16:14 parameter_bridge_52790_1797322238121.log
    -rw-rw-r-- 1 li li      782 Dec 15 16:14 rviz2_55824_1797322426712.log
    -rw-rw-r-- 1 li li       71 Dec 15 16:14 ego_planner_node_55694_1797322421609.log
    -rw-rw-r-- 1 li li      411 Dec 15 16:14 static_transform_publisher_55695_1797322421553.log
    -rw-rw-r-- 1 li li      416 Dec 15 16:14 static_transform_publisher_55696_1797322421551.log
    -rw-rw-r-- 1 li li      146 Dec 15 16:14 traj_server_55697_1797322421596.log
    drwxrwxr-x 2 li li     4096 Dec 15 16:13 2026-12-15-16-13-46-534725-li-55810
    drwxrwxr-x 2 li li     4096 Dec 15 16:13 2026-12-15-16-13-41-474130-li-55691
    -rw-rw-r-- 1 li li      600 Dec 15 16:12 python3_52679_1797322231396.log
    -rw-rw-r-- 1 li li        0 Dec 15 16:10 python3_52791_1797322238445.log
    drwxrwxr-x 2 li li     4096 Dec 15 16:10 2026-12-15-16-10-38-302173-li-52787
    drwxrwxr-x 2 li li     4096 Dec 15 16:10 2026-12-15-16-10-38-030423-li-52772
    -rw-rw-r-- 1 li li    14032 Dec 15 16:07 mavros_node_48979_1797321984011.log
    -rw-rw-r-- 1 li li      391 Dec 15 16:07 parameter_bridge_48831_1797321983692.log
    -rw-rw-r-- 1 li li       74 Dec 15 16:07 python3_50067_1797322024483.log
    -rw-rw-r-- 1 li li       74 Dec 15 16:06 python3_49677_1797321993566.log
    -rw-rw-r-- 1 li li        0 Dec 15 16:06 python3_48832_1797321984005.log
    drwxrwxr-x 2 li li     4096 Dec 15 16:06 2026-12-15-16-06-23-862860-li-48828
    drwxrwxr-x 2 li li     4096 Dec 15 16:06 2026-12-15-16-06-23-601884-li-48823
    -rw-rw-r-- 1 li li   622577 Dec 15 15:42 python3_31058_1797320417845.log
    -rw-rw-r-- 1 li li    12771 Dec 15 15:42 mavros_node_30078_1797320388882.log
    -rw-rw-r-- 1 li li      391 Dec 15 15:42 parameter_bridge_29942_1797320388537.log
    -rw-rw-r-- 1 li li      938 Dec 15 15:42 rviz2_31694_1797320467060.log
    -rw-rw-r-- 1 li li       71 Dec 15 15:42 ego_planner_node_31483_1797320454629.log
    -rw-rw-r-- 1 li li      411 Dec 15 15:42 static_transform_publisher_31484_1797320454575.log
    -rw-rw-r-- 1 li li      416 Dec 15 15:42 static_transform_publisher_31485_1797320454579.log
    -rw-rw-r-- 1 li li      146 Dec 15 15:42 traj_server_31486_1797320454627.log
    drwxrwxr-x 2 li li     4096 Dec 15 15:41 2026-12-15-15-41-06-835250-li-31680
    drwxrwxr-x 2 li li     4096 Dec 15 15:40 2026-12-15-15-40-54-495781-li-31480
    -rw-rw-r-- 1 li li      381 Dec 15 15:40 python3_31018_1797320415609.log
    -rw-rw-r-- 1 li li        0 Dec 15 15:39 python3_29943_1797320388858.log
    drwxrwxr-x 2 li li     4096 Dec 15 15:39 2026-12-15-15-39-48-724352-li-29939
    drwxrwxr-x 2 li li     4096 Dec 15 15:39 2026-12-15-15-39-48-456162-li-29934
    -rw-rw-r-- 1 li li    15128 Dec 15 15:39 mavros_node_18586_1797319481503.log
    -rw-rw-r-- 1 li li      391 Dec 15 15:39 parameter_bridge_18450_1797319481191.log
    -rw-rw-r-- 1 li li        0 Dec 15 15:39 python3_29584_1797320358572.log
    -rw-rw-r-- 1 li li    18056 Dec 15 15:26 python3_19821_1797319574657.log
    -rw-rw-r-- 1 li li        0 Dec 15 15:24 python3_18451_1797319481501.log
    drwxrwxr-x 2 li li     4096 Dec 15 15:24 2026-12-15-15-24-41-357502-li-18447
    total 4
    -rw-rw-r-- 1 li li 2549 Nov 20 10:46 ego_sitl_rviz_debug.md
    total 4
    drwxrwxr-x 2 li li 4096 Oct 28 15:25 2026-10-28
    total 24
    drwxrwxr-x 27 li li 4096 Dec 15 16:07 log
    -rw-rw-r--  1 li li 1006 Dec 15 16:02 README.md
    drwxrwxr-x  6 li li 4096 Dec 15 15:58 src
    -rw-rw-r--  1 li li 1599 Aug 20 19:49 mode_key.py
    drwxrwxr-x  6 li li 4096 Aug 20 16:43 build
    drwxrwxr-x  6 li li 4096 Aug 20 16:43 install
      59487 bash            /bin/bash -c date -Ins; ls -lt /home/li/.ros/log | head -55; ls -lt /home/li/sitl_proj/my_record; ls -lt /home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/log | head -25; ls -lt /home/li/px4_ego | head -20; ps -eo pid,comm,args | rg 'ego_plann
      59503 rg              rg ego_planner|traj_server|offboard_control_test|px4_sitl|ros2 bag
    ✓ • 0ms

## Activity

    $ cd /home/li/.ros/log && for f in python3_57150_1797322476276.log 2026-12-15-16-15-00-796998-li-57502/launch.log 2026-12-15-16-14-29-202009-li-56330/launch.log 2026-12-15-16-13-41-474130-li-55691/launch.log; do ls -l "$f"; head -30 "$f"; done; rg -n -i 'collision|obstacle|emergency|replan|depth|odom|trigger|fail|warning|warn|error|goal' ego_planner_node_57505_1797322500930.log | head -45; ls -lh 2026-12-15-16-*/* | tail -27; rg -n -i 'impact|collision|crash|freefall|failsafe|disarm|arming|offboard|logger|\.ulg|land' 2026-12-15-16-14-*/launch.log mavros_node_56480_1797322469350.log | tail -80; find /home/li -name '*.ulg' -mmin -35 2>/dev/null | head -35
    -rw-rw-r-- 1 li li 4018 Dec 15 16:15 python3_57150_1797322476276.log
    [INFO] [1797322476.406591383] [ego_pos_command_publisher]: manual control
    [INFO] [1797322489.603443644] [ego_pos_command_publisher]: takeoff
    [INFO] [1797322507.483436781] [ego_pos_command_publisher]: waiting for EGO trajectory, holding position
    [INFO] [1797322525.863054647] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322526.383261020] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322526.863531330] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322527.363503709] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322527.863505805] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322528.383527618] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322528.863472994] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322529.363460740] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322529.863532161] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322530.363546297] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322530.882975431] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322531.383173140] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322531.883044948] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322532.363460274] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322532.863506978] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322533.382896221] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322533.863414406] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322534.363386281] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322534.882856022] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322535.383662042] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322535.882851794] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322536.363315757] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322536.863495818] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322537.363549794] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322537.882822827] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322538.383067712] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322538.883590433] [ego_pos_command_publisher]: offboard velocity
    -rw-rw-r-- 1 li li 1245 Dec 15 16:15 2026-12-15-16-15-00-796998-li-57502/launch.log
    1797322500.7976453 [INFO] [launch]: All log files can be found below /home/li/.ros/log/2026-12-15-16-15-00-796998-li-57502
    1797322500.7977371 [INFO] [launch]: Default logging verbosity is set to INFO
    1797322500.8621316 [INFO] [ego_planner_node-1]: process started with pid [57505]
    1797322500.8622301 [INFO] [static_transform_publisher-2]: process started with pid [57506]
    1797322500.8622763 [INFO] [static_transform_publisher-3]: process started with pid [57507]
    1797322500.8623183 [INFO] [traj_server-4]: process started with pid [57508]
    1797322544.1098480 [WARNING] [launch]: user interrupted with ctrl-c (SIGINT)
    1797322544.2236154 [INFO] [static_transform_publisher-3]: process has finished cleanly [pid 57507]
    1797322544.2246859 [INFO] [static_transform_publisher-2]: process has finished cleanly [pid 57506]
    1797322544.2559488 [INFO] [ego_planner_node-1]: process has finished cleanly [pid 57505]
    1797322545.3206868 [ERROR] [traj_server-4]: process has died [pid 57508, exit code -11, cmd '/home/li/sitl_proj/ego_ws/install/ego_planner/lib/ego_planner/traj_server --ros-args -r __node:=drone_0_traj_server --params-file /tmp/launch_params_d_2er2bu -r position_cmd:=drone_0_planning/pos_cmd -r planning/bspline:=drone_0_planning/bspline'].
    -rw-rw-r-- 1 li li 530 Dec 15 16:15 2026-12-15-16-14-29-202009-li-56330/launch.log
    1797322469.2026508 [INFO] [launch]: All log files can be found below /home/li/.ros/log/2026-12-15-16-14-29-202009-li-56330
    1797322469.2027578 [INFO] [launch]: Default logging verbosity is set to INFO
    1797322469.3351271 [INFO] [mavros_node-1]: process started with pid [56480]
    1797322552.5612836 [WARNING] [launch]: user interrupted with ctrl-c (SIGINT)
    1797322552.5626316 [INFO] [mavros_node-1]: sending signal 'SIGINT' to process[mavros_node-1]
    1797322552.7257779 [INFO] [mavros_node-1]: process has finished cleanly [pid 56480]
    -rw-rw-r-- 1 li li 1244 Dec 15 16:14 2026-12-15-16-13-41-474130-li-55691/launch.log
    1797322421.4747686 [INFO] [launch]: All log files can be found below /home/li/.ros/log/2026-12-15-16-13-41-474130-li-55691
    1797322421.4748616 [INFO] [launch]: Default logging verbosity is set to INFO
    1797322421.5388811 [INFO] [ego_planner_node-1]: process started with pid [55694]
    1797322421.5389786 [INFO] [static_transform_publisher-2]: process started with pid [55695]
    1797322421.5390220 [INFO] [static_transform_publisher-3]: process started with pid [55696]
    1797322421.5390553 [INFO] [traj_server-4]: process started with pid [55697]
    1797322458.5136306 [WARNING] [launch]: user interrupted with ctrl-c (SIGINT)
    1797322458.6246564 [INFO] [static_transform_publisher-3]: process has finished cleanly [pid 55696]
    1797322458.6278067 [INFO] [static_transform_publisher-2]: process has finished cleanly [pid 55695]
    1797322458.6576877 [INFO] [ego_planner_node-1]: process has finished cleanly [pid 55694]
    1797322459.7153349 [ERROR] [traj_server-4]: process has died [pid 55697, exit code -6, cmd '/home/li/sitl_proj/ego_ws/install/ego_planner/lib/ego_planner/traj_server --ros-args -r __node:=drone_0_traj_server --params-file /tmp/launch_params_cdohdqo5 -r position_cmd:=drone_0_planning/pos_cmd -r planning/bspline:=drone_0_planning/bspline'].
    1:[WARN] [1797322534.154940991] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.193508
    2:[WARN] [1797322534.155212218] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.280219
    3:[WARN] [1797322534.155289708] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.280091
    4:[WARN] [1797322534.155505079] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.143693
    5:[WARN] [1797322534.155599118] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.274941
    6:[WARN] [1797322534.155640448] [drone_0_ego_planner_node]: Suddenly discovered obstacles. emergency stop! time=0.150000
    7:[WARN] [1797322534.957427365] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    8:[WARN] [1797322534.957640938] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    9:[WARN] [1797322534.957886917] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    10:[WARN] [1797322534.958052397] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    11:[WARN] [1797322534.958262155] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    12:[WARN] [1797322534.958424213] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    13:[WARN] [1797322534.958605544] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    14:[WARN] [1797322534.958766862] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    15:[WARN] [1797322534.958940141] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    16:[WARN] [1797322534.959111234] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    17:[WARN] [1797322534.959283711] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    18:[WARN] [1797322534.959452865] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    19:[WARN] [1797322534.959627254] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    20:[WARN] [1797322534.959794423] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    21:[WARN] [1797322534.959967392] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    22:[WARN] [1797322534.960149608] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    23:[WARN] [1797322534.960323664] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    24:[WARN] [1797322534.960492401] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    25:[WARN] [1797322534.960662201] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    26:[WARN] [1797322534.960829023] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    27:[WARN] [1797322534.974265350] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=3
    28:[WARN] [1797322534.974679051] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    29:[WARN] [1797322534.975381125] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    30:[WARN] [1797322534.975613167] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    31:[WARN] [1797322534.975928562] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    32:[WARN] [1797322534.976226825] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    33:[WARN] [1797322534.976468845] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    34:[WARN] [1797322534.976752289] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    35:[ERROR] [1797322534.977256597] [check_collision_and_rebound]: ERROR! the drone is in obstacle. This should not happen.
    36:[WARN] [1797322534.977967918] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    37:[WARN] [1797322534.978257840] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    38:[WARN] [1797322534.978494923] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    39:[WARN] [1797322534.978663697] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    40:[WARN] [1797322534.979345331] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    41:[WARN] [1797322534.979628558] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    42:[WARN] [1797322534.979888508] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=3
    43:[WARN] [1797322534.980114681] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    44:[WARN] [1797322534.980327029] [distinctiveTrajs]: Can't find the new base points at the opposite within the threshold. i=0, j=0
    45:[WARN] [1797322534.980574864] [rebound_optimize]: First 3 control points in obstacles! return false, t=0.000000
    -rw-rw-r-- 1 li li  23K Dec 15 16:07 2026-12-15-16-06-23-601884-li-48823/launch.log
    -rw-rw-r-- 1 li li  530 Dec 15 16:07 2026-12-15-16-06-23-862860-li-48828/launch.log
    -rw-rw-r-- 1 li li 165K Dec 15 16:14 2026-12-15-16-10-38-030423-li-52772/launch.log
    -rw-rw-r-- 1 li li  530 Dec 15 16:14 2026-12-15-16-10-38-302173-li-52787/launch.log
    -rw-rw-r-- 1 li li 1.3K Dec 15 16:14 2026-12-15-16-13-41-474130-li-55691/launch.log
    -rw-rw-r-- 1 li li  425 Dec 15 16:14 2026-12-15-16-13-46-534725-li-55810/launch.log
    -rw-rw-r-- 1 li li  23K Dec 15 16:15 2026-12-15-16-14-28-950116-li-56325/launch.log
    -rw-rw-r-- 1 li li  530 Dec 15 16:15 2026-12-15-16-14-29-202009-li-56330/launch.log
    -rw-rw-r-- 1 li li 1.3K Dec 15 16:15 2026-12-15-16-15-00-796998-li-57502/launch.log
    -rw-rw-r-- 1 li li  425 Dec 15 16:15 2026-12-15-16-15-16-570195-li-57746/launch.log
    /home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/0/log/2026-12-15/08_12_21.ulg
    /home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/0/log/2026-12-15/08_10_43.ulg
    /home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/0/log/2026-12-15/08_14_34.ulg
    /home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/0/log/2026-12-15/08_06_29.ulg
    ✓ • 535ms

## Activity

    $ for p in python3 /usr/bin/python3 /home/li/miniconda3/bin/python; do "$p" -c 'import pyulog; print(pyulog.__file__)' 2>/dev/null; done; command -v ulog_info; ls -lh /home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/0/log/2026-12-15; rg -n -i 'impact|collision|crash|freefall|failsafe|disarm|arming|offboard|logger|\.ulg|land' /home/li/.ros/log/2026-12-15-16-14-28-950116-li-56325/launch.log /home/li/.ros/log/2026-12-15-16-10-38-030423-li-52772/launch.log | head -100; cat /home/li/.ros/log/python3_52679_1797322231396.log; tail -12 /home/li/.ros/log/python3_57150_1797322476276.log; rg -n 'emergency stop|EMERGENCY_STOP|checkCollisionCallback|time_forward' src/ego-swarm-ros2/planner/ego_planner/src/{ego_replan_fsm,traj_server}.cpp
    /home/li/.local/lib/python3.12/site-packages/pyulog/__init__.py
    /home/li/.local/lib/python3.12/site-packages/pyulog/__init__.py
    /home/li/.local/bin/ulog_info
    total 543M
    -rw-rw-r-- 1 li li 156M Dec 15 15:24 07_14_35.ulg
    -rw-rw-r-- 1 li li 237M Dec 15 15:39 07_24_46.ulg
    -rw-rw-r-- 1 li li  46M Dec 15 15:42 07_39_54.ulg
    -rw-rw-r-- 1 li li  24M Dec 15 16:07 08_06_29.ulg
    -rw-rw-r-- 1 li li  26M Dec 15 16:12 08_10_43.ulg
    -rw-rw-r-- 1 li li  35M Dec 15 16:14 08_12_21.ulg
    -rw-rw-r-- 1 li li  22M Dec 15 16:15 08_14_34.ulg
    [INFO] [1797322231.512687927] [ego_pos_command_publisher]: manual control
    [INFO] [1797322244.997695662] [ego_pos_command_publisher]: takeoff
    [INFO] [1797322322.658052938] [ego_pos_command_publisher]: waiting for EGO trajectory, holding position
    [INFO] [1797322327.977245597] [ego_pos_command_publisher]: landing requested
    [INFO] [1797322328.017158992] [ego_pos_command_publisher]: landing
    [INFO] [1797322333.818033093] [ego_pos_command_publisher]: landing requested
    [INFO] [1797322334.017967867] [ego_pos_command_publisher]: landing
    [INFO] [1797322341.477769410] [ego_pos_command_publisher]: takeoff
    [INFO] [1797322544.363252385] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322544.863200459] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322545.363386462] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322545.863262949] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322546.363303471] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322546.882753312] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322547.382801224] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322547.863206239] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322548.382773173] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322548.863277521] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322549.363202568] [ego_pos_command_publisher]: offboard velocity
    [INFO] [1797322549.883052417] [ego_pos_command_publisher]: offboard velocity
    src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp:23:double time_forward_;
    src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp:79:    Eigen::Vector3d dir = t_cur + time_forward_ <= traj_duration_
    src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp:80:                              ? traj_[0].evaluateDeBoorT(t_cur + time_forward_) - pos
    src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp:262:    node->declare_parameter("traj_server/time_forward", -1.0);
    src/ego-swarm-ros2/planner/ego_planner/src/traj_server.cpp:263:    node->get_parameter("traj_server/time_forward", time_forward_);
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:65:                                                 std::bind(&EGOReplanFSM::checkCollisionCallback, this));
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:460:            "INIT", "WAIT_TARGET", "GEN_NEW_TRAJ", "REPLAN_TRAJ", "EXEC_TRAJ", "EMERGENCY_STOP", "SEQUENTIAL_START"
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:475:            "INIT", "WAIT_TARGET", "GEN_NEW_TRAJ", "REPLAN_TRAJ", "EXEC_TRAJ", "EMERGENCY_STOP", "SEQUENTIAL_START"
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:625:        case EMERGENCY_STOP:
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:711:    void EGOReplanFSM::checkCollisionCallback()
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:722:            RCLCPP_ERROR(node_->get_logger(), "Depth Lost! EMERGENCY_STOP");
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:725:            changeFSMExecState(EMERGENCY_STOP, "SAFETY");
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:779:                        RCLCPP_WARN(node_->get_logger(), "Suddenly discovered obstacles. emergency stop! time=%f",
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:782:                        changeFSMExecState(EMERGENCY_STOP, "SAFETY");
    ✓ • 50ms

## Activity

    $ /usr/bin/python3 - <<'PY'
        from pathlib import Path
        from pyulog import ULog
        p=Path('/home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/0/log/2026-12-15')
        topics=['vehicle_local_position','trajectory_setpoint','vehicle_status','vehicle_land_detected','vehicle_acceleration','vehicle_gps_position','vehicle_angular_velocity','vehicle_command','vehicle_control_mode','vehicle_attitude','vehicle_local_position_setpoint','vehicle_visual_odometry','event','timesync_status']
        for name in ('08_10_43.ulg','08_12_21.ulg','08_14_34.ulg'):
         u=ULog(str(p/name), topics)
         print(name, u.start_timestamp,u.last_timestamp, 'logged', [(round((m.timestamp-u.start_timestamp)/1e6,2),m.message) for m in u.logged_messages if any(w in m.message.lower() for w in ('offboard','armed','disarm','land','crash','fail','takeoff','ground','collision'))][:40])
         for d in u.data_list:
          if d.name in ('vehicle_status','vehicle_gps_position','vehicle_local_position','trajectory_setpoint','vehicle_land_detected','vehicle_acceleration','timesync_status','vehicle_local_position_setpoint'):
           print(d.name,d.multi_id,len(d.data['timestamp']),[k for k in d.data if k in ('timestamp','time_utc_usec','estimated_offset','remote_timestamp','nav_state','arming_state','landed','x','y','z','vx','vy','vz') or k.startswith(('position[','velocity[','xyz['))])
        PY
        nl -ba src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp | sed -n '625,647p;711,794p;839,868p'; rg -n 'obstacles_inflation|resolution|depth_filter_maxdist|virtual_ceil|local_update_range' src/ego-swarm-ros2/planner/ego_planner/launch/advanced_param.launch.py
    08_10_43.ulg 1660000 92796000 logged [(2.16, '[commander] \x1b[32mReady for takeoff!\x1b[0m'), (5.52, '[uxrce_dds_client] successfully created rt/fmu/out/collision_constraints data writer, topic id: 27'), (5.53, '[commander] Armed by external command\t'), (7.28, '[commander] Takeoff detected\t'), (84.34, '[commander] Landing at current position\t'), (84.36, '[commander] Landing at current position\t'), (84.38, '[commander] Landing at current position\t'), (84.4, '[commander] Landing at current position\t'), (84.42, '[commander] Landing at current position\t'), (84.44, '[commander] Landing at current position\t'), (84.46, '[commander] Landing at current position\t'), (84.46, '[commander] Landing at current position\t'), (84.5, '[commander] Landing at current position\t'), (84.51, '[commander] Landing at current position\t'), (84.54, '[commander] Landing at current position\t'), (84.55, '[commander] Landing at current position\t'), (84.57, '[commander] Landing at current position\t'), (84.6, '[commander] Landing at current position\t'), (84.61, '[commander] Landing at current position\t'), (84.63, '[commander] Landing at current position\t'), (84.64, '[commander] Landing at current position\t'), (84.67, '[commander] Landing at current position\t'), (84.7, '[commander] Landing at current position\t'), (84.72, '[commander] Landing at current position\t'), (84.73, '[commander] Landing at current position\t'), (84.75, '[commander] Landing at current position\t'), (84.76, '[commander] Landing at current position\t'), (84.79, '[commander] Landing at current position\t'), (84.82, '[commander] Landing at current position\t'), (84.82, '[commander] Landing at current position\t'), (84.86, '[commander] Landing at current position\t'), (84.87, '[commander] Landing at current position\t'), (84.9, '[commander] Landing at current position\t'), (84.91, '[commander] Landing at current position\t'), (84.93, '[commander] Landing at current position\t'), (84.94, '[commander] Landing at current position\t'), (84.98, '[commander] Landing at current position\t'), (85.0, '[commander] Landing at current position\t'), (85.0, '[commander] Landing at current position\t'), (85.04, '[commander] Landing at current position\t')]
    timesync_status 0 90 ['timestamp', 'remote_timestamp', 'estimated_offset']
    timesync_status 1 91 ['timestamp', 'remote_timestamp', 'estimated_offset']
    trajectory_setpoint 0 457 ['timestamp', 'position[0]', 'position[1]', 'position[2]', 'velocity[0]', 'velocity[1]', 'velocity[2]']
    vehicle_acceleration 0 1824 ['timestamp', 'xyz[0]', 'xyz[1]', 'xyz[2]']
    vehicle_gps_position 0 2763 ['timestamp', 'time_utc_usec']
    vehicle_land_detected 0 102 ['timestamp', 'landed']
    vehicle_local_position 0 11393 ['timestamp', 'x', 'y', 'z', 'vx', 'vy', 'vz']
    vehicle_local_position_setpoint 0 913 ['timestamp', 'x', 'y', 'z', 'vx', 'vy', 'vz']
    vehicle_status 0 492 ['timestamp', 'arming_state', 'nav_state']
    08_12_21.ulg 99492000 224856000 logged [(1.75, '[commander] Takeoff detected\t'), (124.54, '[failsafe] Failsafe activated\t'), (124.64, '[navigator] RTL: land at destination\t')]
    timesync_status 0 125 ['timestamp', 'remote_timestamp', 'estimated_offset']
    timesync_status 1 125 ['timestamp', 'remote_timestamp', 'estimated_offset']
    trajectory_setpoint 0 626 ['timestamp', 'position[0]', 'position[1]', 'position[2]', 'velocity[0]', 'velocity[1]', 'velocity[2]']
    vehicle_acceleration 0 2509 ['timestamp', 'xyz[0]', 'xyz[1]', 'xyz[2]']
    vehicle_gps_position 0 3800 ['timestamp', 'time_utc_usec']
    vehicle_land_detected 0 130 ['timestamp', 'landed']
    vehicle_local_position 0 15672 ['timestamp', 'x', 'y', 'z', 'vx', 'vy', 'vz']
    vehicle_local_position_setpoint 0 1255 ['timestamp', 'x', 'y', 'z', 'vx', 'vy', 'vz']
    vehicle_status 0 257 ['timestamp', 'arming_state', 'nav_state']
    08_14_34.ulg 1624000 79616000 logged [(2.3, '[commander] \x1b[32mReady for takeoff!\x1b[0m'), (5.66, '[uxrce_dds_client] successfully created rt/fmu/out/failsafe_flags data writer, topic id: 91'), (15.08, '[commander] Armed by external command\t'), (16.81, '[commander] Takeoff detected\t'), (76.55, '[failsafe] Failsafe activated\t')]
    timesync_status 0 77 ['timestamp', 'remote_timestamp', 'estimated_offset']
    timesync_status 1 78 ['timestamp', 'remote_timestamp', 'estimated_offset']
    trajectory_setpoint 0 389 ['timestamp', 'position[0]', 'position[1]', 'position[2]', 'velocity[0]', 'velocity[1]', 'velocity[2]']
    vehicle_acceleration 0 1561 ['timestamp', 'xyz[0]', 'xyz[1]', 'xyz[2]']
    vehicle_gps_position 0 2364 ['timestamp', 'time_utc_usec']
    vehicle_land_detected 0 84 ['timestamp', 'landed']
    vehicle_local_position 0 9750 ['timestamp', 'x', 'y', 'z', 'vx', 'vy', 'vz']
    vehicle_local_position_setpoint 0 781 ['timestamp', 'x', 'y', 'z', 'vx', 'vy', 'vz']
    vehicle_status 0 159 ['timestamp', 'arming_state', 'nav_state']
       625            case EMERGENCY_STOP:
       626                {
       627                    if (flag_escape_emergency_) // Avoiding repeated calls
       628                    {
       629                        callEmergencyStop(odom_pos_);
       630                    }
       631                    else
       632                    {
       633                        if (enable_fail_safe_ && odom_vel_.norm() < 0.1)
       634                            changeFSMExecState(GEN_NEW_TRAJ, "FSM");
       635                    }
       636
       637                    flag_escape_emergency_ = false;
       638                    break;
       639                }
       640            }
       641
       642            data_disp_.header.stamp = rclcpp::Clock().now();
       643            data_disp_pub_->publish(data_disp_);
       644
       645        force_return:;
       646            // exec_timer_.start();
       647            if (exec_timer_ && exec_timer_->is_canceled())
       711        void EGOReplanFSM::checkCollisionCallback()
       712        {
       713            LocalTrajData* info = &planner_manager_->local_data_;
       714            auto map = planner_manager_->grid_map_;
       715
       716            if (exec_state_ == WAIT_TARGET || info->start_time_.seconds() < 1e-5)
       717                return;
       718
       719            /* ---------- check lost of depth ---------- */
       720            if (map->getOdomDepthTimeout())
       721            {
       722                RCLCPP_ERROR(node_->get_logger(), "Depth Lost! EMERGENCY_STOP");
       723
       724                enable_fail_safe_ = false;
       725                changeFSMExecState(EMERGENCY_STOP, "SAFETY");
       726            }
       727
       728            /* ---------- check trajectory ---------- */
       729            constexpr double time_step = 0.01;
       730            // double t_cur = (ros::Time::now() - info->start_time_).toSec();
       731            double t_cur = (rclcpp::Clock().now() - info->start_time_).seconds();
       732
       733            Eigen::Vector3d p_cur = info->position_traj_.evaluateDeBoorT(t_cur);
       734            const double CLEARANCE = 1.0 * planner_manager_->getSwarmClearance();
       735            // double t_cur_global = ros::Time::now().toSec();
       736            double t_cur_global = rclcpp::Clock().now().seconds();
       737
       738            double t_2_3 = info->duration_ * 2 / 3;
       739            for (double t = t_cur; t < info->duration_; t += time_step)
       740            {
       741                if (t_cur < t_2_3 && t >= t_2_3)
       742                    // If t_cur < t_2_3, only the first 2/3 partition of the trajectory is considered valid and will get checked.
       743                    break;
       744
       745                bool occ = false;
       746                occ |= map->getInflateOccupancy(info->position_traj_.evaluateDeBoorT(t));
       747
       748                for (size_t id = 0; id < planner_manager_->swarm_trajs_buf_.size(); id++)
       749                {
       750                    if ((planner_manager_->swarm_trajs_buf_.at(id).drone_id != (int)id) || (planner_manager_->
       751                        swarm_trajs_buf_.at(id).drone_id == planner_manager_->pp_.drone_id))
       752                    {
       753                        continue;
       754                    }
       755
       756                    double t_X = t_cur_global - planner_manager_->swarm_trajs_buf_.at(id).start_time_.seconds();
       757                    Eigen::Vector3d swarm_pridicted = planner_manager_->swarm_trajs_buf_.at(id).position_traj_.
       758                                                                        evaluateDeBoorT(t_X);
       759                    double dist = (p_cur - swarm_pridicted).norm();
       760
       761                    if (dist < CLEARANCE)
       762                    {
       763                        occ = true;
       764                        break;
       765                    }
       766                }
       767
       768                if (occ)
       769                {
       770                    if (planFromCurrentTraj()) // Make a chance
       771                    {
       772                        changeFSMExecState(EXEC_TRAJ, "SAFETY");
       773                        publishSwarmTrajs(false);
       774                    }
       775                    else
       776                    {
       777                        if (t - t_cur < emergency_time_) // 0.8s of emergency time
       778                        {
       779                            RCLCPP_WARN(node_->get_logger(), "Suddenly discovered obstacles. emergency stop! time=%f",
       780                                        t - t_cur);
       781
       782                            changeFSMExecState(EMERGENCY_STOP, "SAFETY");
       783                        }
       784                        else
       785                        {
       786                            RCLCPP_WARN(node_->get_logger(), "current traj in collision, replan.");
       787                            changeFSMExecState(REPLAN_TRAJ, "SAFETY");
       788                        }
       789                    }
       790                    break;
       791                }
       792            }
       793        }
       794
       839                /* 3. publish traj for visualization */
       840                visualization_->displayOptimalList(info->position_traj_.get_control_points(), 0);
       841            }
       842
       843            return plan_and_refine_success;
       844        }
       845
       846        void EGOReplanFSM::publishSwarmTrajs(bool startup_pub)
       847        {
       848            auto info = &planner_manager_->local_data_;
       849
       850            traj_utils::msg::Bspline bspline;
       851            bspline.order = 3;
       852            bspline.start_time = info->start_time_;
       853            bspline.drone_id = planner_manager_->pp_.drone_id;
       854            bspline.traj_id = info->traj_id_;
       855
       856            Eigen::MatrixXd pos_pts = info->position_traj_.getControlPoint();
       857            bspline.pos_pts.reserve(pos_pts.cols());
       858            for (int i = 0; i < pos_pts.cols(); ++i)
       859            {
       860                geometry_msgs::msg::Point pt;
       861                pt.x = pos_pts(0, i);
       862                pt.y = pos_pts(1, i);
       863                pt.z = pos_pts(2, i);
       864                bspline.pos_pts.push_back(pt);
       865            }
       866
       867            Eigen::VectorXd knots = info->position_traj_.getKnot();
       868
    153:            {'grid_map/resolution': 0.1},
    157:            {'grid_map/local_update_range_x': 5.5},
    158:            {'grid_map/local_update_range_y': 5.5},
    159:            {'grid_map/local_update_range_z': 4.5},
    160:            {'grid_map/obstacles_inflation': 0.19},
    171:            {'grid_map/depth_filter_maxdist': 5.0},
    185:            {'grid_map/virtual_ceil_height': 2.9},
    ✓ • 499ms

## Activity

    $ /usr/bin/python3 - <<'PY'
        from pyulog import ULog
        from pathlib import Path
        import numpy as np
        p=Path('/home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/0/log/2026-12-15')
        names=['vehicle_local_position','trajectory_setpoint','vehicle_status','vehicle_land_detected','vehicle_acceleration','vehicle_gps_position','timesync_status','vehicle_attitude','vehicle_angular_velocity']
        for f in ('08_12_21.ulg','08_14_34.ulg'):
         u=ULog(str(p/f),names)
         d={x.name:x.data for x in u.data_list if x.multi_id==0}
         for x in (o for o in u.data_list if o.name=='timesync_status'):
          print(f,x.multi_id, {k: x.data[k][-1] for k in x.data})
         gps=d['vehicle_gps_position']
         good=gps['time_utc_usec']>1e15
         print('gps wall offset', np.median(gps['time_utc_usec'][good].astype(float)-gps['timestamp'][good])/1e6 if np.any(good) else None)
         print('sync first last', {k:(int(v[0]),int(v[-1])) for k,v in d['timesync_status'].items()})
         status=d['vehicle_status']
         print('modes',[(round(status['timestamp'][i]/1e6,2), int(status['nav_state'][i]), int(status['arming_state'][i])) for i in range(len(status['timestamp'])) if not i or status['nav_state'][i]!=status['nav_state'][i-1] or status['arming_state'][i]!=status['arming_state'][i-1]])
         print('logged critical',[(round(m.timestamp/1e6,2),m.message.strip()) for m in u.logged_messages if m.log_level <= '4'][-20:])
         if f!='08_14_34.ulg': continue
         arr=d['trajectory_setpoint']; lp=d['vehicle_local_position']
         av=d['vehicle_acceleration']; ang=d['vehicle_angular_velocity']
         for t in range(53,79):
          def sample(name, keys):
           msg=d[name]; i=np.argmin(abs(msg['timestamp'].astype(float)/1e6-t))
           return tuple(round(float(msg[k][i]),2) for k in keys)
          take=(av['timestamp']>=t*1e6)&(av['timestamp']<(t+1)*1e6)
          peak=np.linalg.norm(np.array([av[f'xyz[{i}]'][take] for i in range(3)]),axis=0).max(initial=0)
          print(t,'lp',sample('vehicle_local_position',('x','y','z','vx','vy','vz')),'sp',sample('trajectory_setpoint',[f'{k}[{i}]' for k in ('position','velocity') for i in range(3)]),'pkAcc',round(peak,1))
        PY
        ls -l /home/li/.simulation-gazebo/worlds/ego.sdf; rg -n '<model name=|<pose>|<radius>' /home/li/.simulation-gazebo/worlds/ego.sdf | head -110; rg -n '(Depth Lost|emergency stop|current traj in collision|drone is in obstacle)' /home/li/.ros/log/ego_planner_node_57505_1797322500930.log | awk 'NR<=12{print} END{print "matching lines:",NR}'
    08_12_21.ulg 0 {'timestamp': 224780000, 'remote_timestamp': 1797322466804276, 'observed_offset': -1797322242024276, 'estimated_offset': -1797322241999036, 'round_trip_time': 0, 'source_protocol': 2}
    08_12_21.ulg 1 {'timestamp': 224396000, 'remote_timestamp': 1797322466417763, 'observed_offset': -1797322242021763, 'estimated_offset': -1797322242021356, 'round_trip_time': 0, 'source_protocol': 0}
    gps wall offset None
    sync first last {'timestamp': (99860000, 224780000), 'remote_timestamp': (1797322341857573, 1797322466804276), 'observed_offset': (-1797322241997573, -1797322242024276), 'estimated_offset': (-1797322241995438, -1797322241999036), 'round_trip_time': (0, 0), 'source_protocol': (2, 2)}
    modes [(99.49, 14, 2), (224.03, 5, 2)]
    Traceback (most recent call last):
      File "<stdin>", line 17, in <module>
    TypeError: '<=' not supported between instances of 'int' and 'str'
    -rw-rw-r-- 1 li li 84262 Sep  7 19:32 /home/li/.simulation-gazebo/worlds/ego.sdf
    17:    <model name='ground_plane'>
    85:    <model name='blank'>
    269:    <model name='unit_cylinder'>
    291:              <radius>0.5</radius>
    318:              <radius>0.5</radius>
    373:    <model name='unit_cylinder_0'>
    395:              <radius>0.5</radius>
    422:              <radius>0.5</radius>
    477:    <model name='unit_cylinder_1'>
    499:              <radius>0.5</radius>
    526:              <radius>0.5</radius>
    581:    <model name='unit_cylinder_0_0'>
    603:              <radius>0.3</radius>
    630:              <radius>0.5</radius>
    685:    <model name='unit_cylinder_0_1'>
    707:              <radius>0.3</radius>
    734:              <radius>0.5</radius>
    789:    <model name='unit_cylinder_0_2'>
    811:              <radius>0.3</radius>
    838:              <radius>0.5</radius>
    893:    <model name='unit_cylinder_0_3'>
    915:              <radius>0.3</radius>
    942:              <radius>0.5</radius>
    997:    <model name='unit_cylinder_0_4'>
    1019:              <radius>0.3</radius>
    1046:              <radius>0.5</radius>
    1101:    <model name='unit_cylinder_0_5'>
    1123:              <radius>0.3</radius>
    1150:              <radius>0.5</radius>
    1205:    <model name='unit_cylinder_0_6'>
    1227:              <radius>0.3</radius>
    1254:              <radius>0.5</radius>
    1309:    <model name='unit_cylinder_2'>
    1331:              <radius>0.5</radius>
    1358:              <radius>0.5</radius>
    1413:    <model name='unit_cylinder_3'>
    1435:              <radius>0.5</radius>
    1462:              <radius>0.5</radius>
    1517:    <model name='unit_cylinder_4'>
    1539:              <radius>0.5</radius>
    1566:              <radius>0.5</radius>
    1626:      <model name='blank'>
    1654:      <model name='ground_plane'>
    1664:      <model name='unit_cylinder'>
    1674:      <model name='unit_cylinder_0'>
    1684:      <model name='unit_cylinder_0_0'>
    1694:      <model name='unit_cylinder_0_1'>
    1704:      <model name='unit_cylinder_0_2'>
    1714:      <model name='unit_cylinder_0_2_clone'>
    1724:      <model name='unit_cylinder_0_3'>
    1734:      <model name='unit_cylinder_0_4'>
    1744:      <model name='unit_cylinder_0_5'>
    1754:      <model name='unit_cylinder_0_6'>
    1764:      <model name='unit_cylinder_0_6_clone'>
    1774:      <model name='unit_cylinder_0_6_clone_0'>
    1784:      <model name='unit_cylinder_0_6_clone_clone'>
    1794:      <model name='unit_cylinder_1'>
    1804:      <model name='unit_cylinder_2'>
    1814:      <model name='unit_cylinder_2_clone'>
    1824:      <model name='unit_cylinder_3'>
    1834:      <model name='unit_cylinder_4'>
    1844:      <model name='unit_cylinder_4_clone'>
    1865:    <model name='unit_cylinder_0_6_clone'>
    1887:              <radius>0.3</radius>
    1914:              <radius>0.5</radius>
    1969:    <model name='unit_cylinder_0_6_clone_clone'>
    1991:              <radius>0.3</radius>
    2018:              <radius>0.5</radius>
    2073:    <model name='unit_cylinder_4_clone'>
    2095:              <radius>0.5</radius>
    2122:              <radius>0.5</radius>
    2177:    <model name='unit_cylinder_0_6_clone_0'>
    2199:              <radius>0.3</radius>
    2226:              <radius>0.5</radius>
    2281:    <model name='unit_cylinder_0_2_clone'>
    2303:              <radius>0.3</radius>
    2330:              <radius>0.5</radius>
    2385:    <model name='unit_cylinder_2_clone'>
    2407:              <radius>0.5</radius>
    2434:              <radius>0.5</radius>
    6:[WARN] [1797322534.155640448] [drone_0_ego_planner_node]: Suddenly discovered obstacles. emergency stop! time=0.150000
    35:[ERROR] [1797322534.977256597] [check_collision_and_rebound]: ERROR! the drone is in obstacle. This should not happen.
    46:[ERROR] [1797322534.980962200] [check_collision_and_rebound]: ERROR! the drone is in obstacle. This should not happen.
    49:[ERROR] [1797322534.992220264] [check_collision_and_rebound]: ERROR! the drone is in obstacle. This should not happen.
    58:[ERROR] [1797322534.996067099] [check_collision_and_rebound]: ERROR! the drone is in obstacle. This should not happen.
    59:[ERROR] [1797322534.996442349] [check_collision_and_rebound]: ERROR! the drone is in obstacle. This should not happen.
    66:[ERROR] [1797322534.998938983] [check_collision_and_rebound]: ERROR! the drone is in obstacle. This should not happen.
    69:[ERROR] [1797322534.999791949] [check_collision_and_rebound]: ERROR! the drone is in obstacle. This should not happen.
    72:[ERROR] [1797322535.000310592] [check_collision_and_rebound]: ERROR! the drone is in obstacle. This should not happen.
    75:[ERROR] [1797322535.011361540] [check_collision_and_rebound]: ERROR! the drone is in obstacle. This should not happen.
    81:[ERROR] [1797322535.012891996] [check_collision_and_rebound]: ERROR! the drone is in obstacle. This should not happen.
    83:[ERROR] [1797322535.013536604] [check_collision_and_rebound]: ERROR! the drone is in obstacle. This should not happen.
    matching lines: 466
    ✓ • 225ms

## Activity

    $ /usr/bin/python3 - <<'PY'
        from pyulog import ULog
        from pathlib import Path
        from datetime import datetime
        import numpy as np
        p=Path('/home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/0/log/2026-12-15')
        names=['vehicle_local_position','trajectory_setpoint','vehicle_status','vehicle_land_detected','vehicle_acceleration','timesync_status','vehicle_angular_velocity','vehicle_attitude']
        for f in ('08_12_21.ulg','08_14_34.ulg'):
         u=ULog(str(p/f),names)
         d={x.name:x.data for x in u.data_list if x.multi_id==0}
         s=d['timesync_status']; offset=np.median(s['estimated_offset'])/1e6
         print(f,'offset',offset, 'estimated_offset range',np.ptp(s['estimated_offset'])/1e6)
         for wall in (1797322421.5,1797322426.7,1797322458.5) if f.startswith('08_12') else (1797322525.863,1797322534.15564,1797322534.977,1797322544.109):
          print('event', datetime.fromtimestamp(wall).isoformat(timespec='milliseconds'), 'px4 time',round(wall+offset,3))
         status=d['vehicle_status']
         print('modes',[(round(status['timestamp'][i]/1e6,2), int(status['nav_state'][i]), int(status['arming_state'][i])) for i in range(len(status['timestamp'])) if not i or status['nav_state'][i]!=status['nav_state'][i-1] or status['arming_state'][i]!=status['arming_state'][i-1]])
         if f.startswith('08_12'):
          a=d['vehicle_local_position']; sp=d['trajectory_setpoint']; keep=(a['timestamp']/1e6>185)&(a['timestamp']/1e6<216)
          print('first test range', {k:tuple(np.round([np.min(a[k][keep]),np.max(a[k][keep])],3)) for k in ('x','y','z')},'setpoint positions',*[np.unique(np.round(sp[f'position[{j}]'][(sp['timestamp']/1e6>185)&(sp['timestamp']/1e6<216)],3)) for j in range(3)])
          continue
         av=d['vehicle_acceleration']
         def sample(t,name,keys):
          msg=d[name]; i=np.argmin(abs(msg['timestamp'].astype(float)/1e6-t))
          return tuple(round(float(msg[k][i]),3) for k in keys)
         for t in [55,56,57,58,60,62,63,64,64.2,64.4,64.6,64.8,65,65.2,65.4,65.6,66,67,68,70,74,77]:
          take=(av['timestamp']>=t*1e6)&(av['timestamp']<(t+.2)*1e6)
          peak=np.linalg.norm(np.array([av[f'xyz[{i}]'][take] for i in range(3)]),axis=0).max(initial=0)
          print(t,'lp',sample(t,'vehicle_local_position',('x','y','z','vx','vy','vz','heading')),'sp',sample(t,'trajectory_setpoint',[f'{k}[{i}]' for k in ('position','velocity') for i in range(3)] + ['yaw']),'peakAcc',round(peak,1))
        PY
        rg -n 'cam2body_|depthOdomCallback' src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp; rg -n 'sensor name|depth_camera|<pose|<horizontal_fov|<far>|<width>' /home/li/.simulation-gazebo/models/{x500_depth,oak-d-lite}/model.sdf | head -80
    08_12_21.ulg offset -1797322241.995644 estimated_offset range 0.003598
    event 2026-12-15T16:13:41.500 px4 time 179.504
    event 2026-12-15T16:13:46.700 px4 time 184.704
    event 2026-12-15T16:14:18.500 px4 time 216.504
    modes [(99.49, 14, 2), (224.03, 5, 2)]
    first test range {'x': (-0.024, 0.036), 'y': (0.001, 0.07), 'z': (-0.917, -0.882)} setpoint positions [0.] [0.041] [-0.9]
    08_14_34.ulg offset -1797322472.902604 estimated_offset range 0.004336
    event 2026-12-15T16:15:25.863 px4 time 52.96
    event 2026-12-15T16:15:34.155 px4 time 61.253
    event 2026-12-15T16:15:34.977 px4 time 62.074
    event 2026-12-15T16:15:44.109 px4 time 71.206
    modes [(1.62, 4, 1), (16.71, 14, 2), (78.17, 5, 2)]
    55 lp (-0.2, 0.951, -0.897, -0.038, 1.075, 0.005, 1.428) sp (-0.073, 1.088, -0.902, 0.094, 0.78, -0.002, 1.273) peakAcc 9.9
    56 lp (-0.084, 1.845, -0.901, 0.323, 0.728, -0.006, 1.041) sp (0.113, 1.707, -0.905, 0.278, 0.535, -0.005, 0.964) peakAcc 9.8
    57 lp (0.396, 2.353, -0.922, 0.464, 0.372, 0.002, 0.905) sp (0.434, 2.176, -0.912, 0.329, 0.42, -0.008, 0.96) peakAcc 9.8
    58 lp (0.827, 2.674, -0.937, 0.302, 0.286, 0.007, 1.092) sp (0.723, 2.592, -0.922, 0.241, 0.436, -0.012, 1.228) peakAcc 9.8
    60 lp (1.03, 3.524, -0.957, -0.075, 0.603, -0.007, 1.629) sp (0.922, 3.601, -0.95, -0.022, 0.529, -0.013, 1.665) peakAcc 9.8
    62 lp (0.843, 4.357, -0.975, -0.015, 0.033, 0.063, 0.45) sp (0.894, 4.187, -0.969, 0.0, 0.0, 0.0, 1.655) peakAcc 9.7
    63 lp (0.903, 4.321, -0.93, 0.012, -0.027, -0.01, 0.622) sp (0.894, 4.187, -0.969, 0.0, 0.0, 0.0, 1.655) peakAcc 9.8
    64 lp (0.797, 4.246, -0.886, -0.256, -0.147, 0.059, 0.759) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 11.1
    64.2 lp (0.7, 4.217, -0.889, -0.676, -0.125, -0.052, 0.959) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 10.4
    64.4 lp (0.486, 4.196, -0.908, -1.154, -0.122, -0.119, 1.12) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 10.4
    64.6 lp (0.196, 4.174, -0.946, -1.315, -0.168, -0.2, 1.209) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 9.9
    64.8 lp (-0.074, 4.137, -0.991, -1.15, -0.23, -0.18, 1.225) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 9.6
    65 lp (-0.263, 4.089, -1.02, -0.797, -0.263, -0.092, 1.188) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 9.6
    65.2 lp (-0.351, 4.039, -1.025, -0.371, -0.241, -0.003, 1.129) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 9.8
    65.4 lp (-0.341, 4.005, -1.013, 0.049, -0.16, 0.058, 1.077) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 9.8
    65.6 lp (-0.249, 3.995, -0.99, 0.41, -0.048, 0.09, 1.051) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 9.9
    66 lp (0.076, 4.052, -0.939, 0.85, 0.153, 0.082, 1.077) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 9.9
    67 lp (0.893, 4.266, -0.905, 0.404, 0.042, -0.137, 1.095) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 10.6
    68 lp (1.12, 4.135, -0.947, 0.375, -0.232, 0.02, 0.984) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 10.3
    70 lp (0.23, 4.173, -0.906, 0.028, 0.41, 0.051, 1.042) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 9.9
    74 lp (0.859, 4.36, -0.955, 0.134, 0.222, -0.078, 0.789) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 9.6
    77 lp (-0.049, 3.983, -0.993, -0.627, -0.069, -0.031, 1.214) sp (0.825, 4.266, -0.906, 0.0, 0.0, 0.0, 1.103) peakAcc 9.8
    133:    md_.cam2body_ << 0.0, 0.0, 1.0, 0.0,
    166:            std::bind(&GridMap::depthOdomCallback, this, std::placeholders::_1, std::placeholders::_2));
    1023:    Eigen::Quaterniond cam2body_q = Eigen::Quaterniond(odom->pose.pose.orientation.w,
    1027:    Eigen::Matrix3d cam2body_r_m = cam2body_q.toRotationMatrix();
    1028:    md_.cam2body_.block<3, 3>(0, 0) = cam2body_r_m;
    1029:    md_.cam2body_(0, 3) = odom->pose.pose.position.x;
    1030:    md_.cam2body_(1, 3) = odom->pose.pose.position.y;
    1031:    md_.cam2body_(2, 3) = odom->pose.pose.position.z;
    1032:    md_.cam2body_(3, 3) = 1.0;
    1035:void GridMap::depthOdomCallback(const sensor_msgs::msg::Image::ConstPtr& img,
    1051:    Eigen::Matrix4d cam_T = body2world * md_.cam2body_;
    rg: /home/li/.simulation-gazebo/models/oak-d-lite/model.sdf: No such file or directory (os error 2)
    /home/li/.simulation-gazebo/models/x500_depth/model.sdf:9:      <pose>.12 .03 .242 0 0 0</pose>
    /home/li/.simulation-gazebo/models/x500_depth/model.sdf:14:      <pose relative_to="base_link">.12 .03 .242 0 0 0</pose>
    ✓ • 357ms

## Assistant

第一轮的 PX4 日志显示飞机一直在跟踪起飞驻留点。第二轮的规划日志记录了重规划失败和紧急停止。我正在用 PX4 ULog 核对停止指令何时到达，以及当时飞机还在以多快的速度向前飞。

## Activity

    $ /usr/bin/python3 - <<'PY'
        from pyulog import ULog
        import numpy as np
        from datetime import datetime
        from xml.etree import ElementTree as ET
        f='/home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/0/log/2026-12-15/08_14_34.ulg'
        u=ULog(f,['vehicle_local_position','trajectory_setpoint','timesync_status','vehicle_acceleration','vehicle_angular_velocity'])
        ds={d.name:d.data for d in u.data_list if d.multi_id==0}; offset=np.median(ds['timesync_status']['estimated_offset'])/1e6
        def row(name,t,keys):
         d=ds[name]; i=np.abs(d['timestamp']/1e6-t).argmin()
         return [round(float(d[k][i]),3) for k in keys]
        for elapsed in (-0.25,0,.1,.15,.2,.3,.4,.5,.6,.82):
         t=1797322534.15564+offset+elapsed
         a=row('vehicle_local_position',t,['x','y','z','vx','vy','vz','heading'])
         sp=row('trajectory_setpoint',t,[f'{k}[{i}]' for k in ('position','velocity') for i in range(3)])
         print(round(elapsed,2), 'ned',a,'sp',sp,'acc',row('vehicle_acceleration',t,[f'xyz[{i}]' for i in range(3)]),'rates',row('vehicle_angular_velocity',t,[f'xyz[{i}]' for i in range(3)]))
        r=ET.parse('/home/li/.simulation-gazebo/worlds/ego.sdf')
        w=r.find('world'); print('world state nearby columns')
        for s in w.find('state').findall('model'):
         n=s.get('name'); pose=s.find('pose')
         if pose is None or 'cylinder' not in n: continue
         x,y,z,*_=map(float,pose.text.split())
         if -3 < x < 0 and -0.3 < y < 3:
          m=w.find(f"model[@name='{n}']")
          rr=m.find('.//collision/geometry/cylinder/radius') if m is not None else None
          print(n, x,y,z, 'radius', rr.text if rr is not None else '?')
        print('impact candidates')
        for key in ['vehicle_acceleration','vehicle_angular_velocity']:
         a=ds[key]; T=a['timestamp']/1e6; norm=np.linalg.norm(np.array([a[f'xyz[{i}]'] for i in range(3)]),axis=0)
         inds=np.flatnonzero((T>60.8)&(T<62.1)); peaks=inds[np.argsort(norm[inds])[-4:]]
         print(key,[(datetime.fromtimestamp(T[i]-offset).isoformat(timespec='milliseconds'),round(float(norm[i]),3)) for i in peaks])
        PY
        nl -ba src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp | sed -n '130,170p;1035,1072p'; rg -n -A20 'bool EGOReplanFSM::callEmergencyStop|bool EGOPlannerManager::EmergencyStop|void EGOPlannerManager::EmergencyStop' src/ego-swarm-ros2/planner/ego_planner/src; rg -n 'Depth Lost' /home/li/.ros/log/ego_planner_node_57505_1797322500930.log; ls -lh /home/li/.ros/log/ego_planner_node_55694_1797322421609.log
    -0.25 ned [0.916, 4.086, -0.964, -0.13, 0.559, -0.009, 1.693] sp [0.873, 4.119, -0.962, -0.061, 0.506, -0.011] acc [-0.06, 0.018, -9.799] rates [-0.004, -0.006, -0.024]
    0 ned [0.884, 4.206, -0.976, -0.202, 0.361, -0.124, 1.652] sp [0.861, 4.22, -0.964, -0.059, 0.509, -0.01] acc [-1.411, 0.046, -9.089] rates [-0.358, -0.761, -0.71]
    0.1 ned [0.867, 4.229, -0.988, -0.164, 0.299, -0.073, 1.544] sp [0.894, 4.187, -0.969, 0.0, 0.0, 0.0] acc [-1.394, 0.177, -9.474] rates [-0.433, -0.367, -1.504]
    0.15 ned [0.86, 4.238, -0.992, -0.146, 0.289, -0.062, 1.467] sp [0.894, 4.187, -0.969, 0.0, 0.0, 0.0] acc [-1.475, 0.457, -9.464] rates [-0.535, -0.187, -1.703]
    0.2 ned [0.853, 4.249, -0.997, -0.134, 0.278, -0.046, 1.368] sp [0.894, 4.187, -0.969, 0.0, 0.0, 0.0] acc [-1.483, 0.637, -9.239] rates [-0.532, -0.058, -1.816]
    0.3 ned [0.843, 4.266, -1.001, -0.107, 0.274, -0.003, 1.189] sp [0.894, 4.187, -0.969, 0.0, 0.0, 0.0] acc [-1.423, 0.664, -9.168] rates [-0.449, 0.034, -1.883]
    0.4 ned [0.836, 4.287, -1.0, -0.063, 0.277, 0.045, 0.989] sp [0.894, 4.187, -0.969, 0.0, 0.0, 0.0] acc [-1.507, 0.722, -9.255] rates [-0.383, 0.059, -1.924]
    0.5 ned [0.836, 4.309, -0.994, -0.021, 0.281, 0.081, 0.8] sp [0.894, 4.187, -0.969, 0.0, 0.0, 0.0] acc [-1.947, 0.797, -9.465] rates [-0.324, 0.112, -2.016]
    0.6 ned [0.84, 4.336, -0.984, 0.011, 0.278, 0.103, 0.58] sp [0.894, 4.187, -0.969, 0.0, 0.0, 0.0] acc [-1.602, 0.627, -9.309] rates [-0.267, 0.175, -2.189]
    0.82 ned [0.847, 4.355, -0.97, 0.04, -0.043, 0.085, 0.513] sp [0.894, 4.187, -0.969, 0.0, 0.0, 0.0] acc [-2.441, -0.753, -9.267] rates [0.492, 0.371, 1.254]
    world state nearby columns
    unit_cylinder_0_5 -1e-06 1.12821 -2.5 radius 0.5
    impact candidates
    vehicle_acceleration [('2026-12-15T16:15:33.726', 9.815), ('2026-12-15T16:15:33.826', 9.819), ('2026-12-15T16:15:34.826', 10.448), ('2026-12-15T16:15:34.126', 11.117)]
    vehicle_angular_velocity [('2026-12-15T16:15:34.742', 2.186), ('2026-12-15T16:15:34.758', 2.212), ('2026-12-15T16:15:34.766', 2.225), ('2026-12-15T16:15:34.778', 2.242)]
       130        md_.proj_points_.resize(640 * 480 / mp_.skip_pixel_ / mp_.skip_pixel_);
       131        md_.proj_points_cnt = 0;
       132
       133        md_.cam2body_ << 0.0, 0.0, 1.0, 0.0,
       134            -1.0, 0.0, 0.0, 0.0,
       135            0.0, -1.0, 0.0, 0.0,
       136            0.0, 0.0, 0.0, 1.0;
       137
       138        /* init callback */
       139
       140        // 初始化 message_filters::Subscriber
       141        depth_sub_ = std::make_shared<message_filters::Subscriber<sensor_msgs::msg::Image>>(
       142            node_, "grid_map/depth", rclcpp::QoS(50).best_effort().get_rmw_qos_profile());
       143
       144        extrinsic_sub_ = node_->create_subscription<nav_msgs::msg::Odometry>(
       145            "/vins_estimator/extrinsic", 10,
       146            std::bind(&GridMap::extrinsicCallback, this, std::placeholders::_1));
       147
       148        if (mp_.pose_type_ == POSE_STAMPED)
       149        {
       150            pose_sub_ = std::make_shared<message_filters::Subscriber<geometry_msgs::msg::PoseStamped>>(
       151                node_, "grid_map/pose", rclcpp::QoS(25).get_rmw_qos_profile());
       152
       153            sync_image_pose_ = std::make_shared<message_filters::Synchronizer<SyncPolicyImagePose>>(
       154                SyncPolicyImagePose(100), *depth_sub_, *pose_sub_);
       155            sync_image_pose_->registerCallback(
       156                std::bind(&GridMap::depthPoseCallback, this, std::placeholders::_1, std::placeholders::_2));
       157        }
       158        else if (mp_.pose_type_ == ODOMETRY)
       159        {
       160            odom_sub_ = std::make_shared<message_filters::Subscriber<nav_msgs::msg::Odometry>>(
       161                node_, "grid_map/odom", rclcpp::QoS(100).best_effort().get_rmw_qos_profile());
       162
       163            sync_image_odom_ = std::make_shared<message_filters::Synchronizer<SyncPolicyImageOdom>>(
       164                SyncPolicyImageOdom(100), *depth_sub_, *odom_sub_);
       165            sync_image_odom_->registerCallback(
       166                std::bind(&GridMap::depthOdomCallback, this, std::placeholders::_1, std::placeholders::_2));
       167        }
       168
       169        // 使用独立的里程计和点云订阅
       170        indep_cloud_sub_ = node_->create_subscription<sensor_msgs::msg::PointCloud2>(
      1035    void GridMap::depthOdomCallback(const sensor_msgs::msg::Image::ConstPtr& img,
      1036                                    const nav_msgs::msg::Odometry::ConstPtr& odom)
      1037    {
      1038        /* get pose */
      1039        Eigen::Quaterniond body_q = Eigen::Quaterniond(odom->pose.pose.orientation.w,
      1040                                                       odom->pose.pose.orientation.x,
      1041                                                       odom->pose.pose.orientation.y,
      1042                                                       odom->pose.pose.orientation.z);
      1043        Eigen::Matrix3d body_r_m = body_q.toRotationMatrix();
      1044        Eigen::Matrix4d body2world;
      1045        body2world.block<3, 3>(0, 0) = body_r_m;
      1046        body2world(0, 3) = odom->pose.pose.position.x;
      1047        body2world(1, 3) = odom->pose.pose.position.y;
      1048        body2world(2, 3) = odom->pose.pose.position.z;
      1049        body2world(3, 3) = 1.0;
      1050
      1051        Eigen::Matrix4d cam_T = body2world * md_.cam2body_;
      1052        md_.camera_pos_(0) = cam_T(0, 3);
      1053        md_.camera_pos_(1) = cam_T(1, 3);
      1054        md_.camera_pos_(2) = cam_T(2, 3);
      1055        md_.camera_r_m_ = cam_T.block<3, 3>(0, 0);
      1056
      1057        /* get depth image */
      1058        cv_bridge::CvImagePtr cv_ptr;
      1059        cv_ptr = cv_bridge::toCvCopy(img, img->encoding);
      1060        if (img->encoding == sensor_msgs::image_encodings::TYPE_32FC1)
      1061        {
      1062            (cv_ptr->image).convertTo(cv_ptr->image, CV_16UC1, mp_.k_depth_scaling_factor_);
      1063        }
      1064        cv_ptr->image.copyTo(md_.depth_image_);
      1065
      1066        md_.occ_need_update_ = true;
      1067        md_.flag_use_depth_fusion = true;
      1068    }
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp:377:    bool EGOPlannerManager::EmergencyStop(Eigen::Vector3d stop_pos)
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-378-    {
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-379-        Eigen::MatrixXd control_points(3, 6);
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-380-        for (int i = 0; i < 6; i++)
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-381-        {
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-382-            control_points.col(i) = stop_pos;
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-383-        }
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-384-
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-385-        updateTrajInfo(UniformBspline(control_points, 3, 1.0), rclcpp::Clock().now());
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-386-
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-387-        return true;
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-388-    }
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-389-
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-390-    bool EGOPlannerManager::checkCollision(int drone_id)
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-391-    {
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-392-        // if (local_data_.start_time_.toSec() < 1e9) // It means my first planning has not started
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-393-        if (local_data_.start_time_.seconds() < 1e9)
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-394-            return false;
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-395-
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-396-        // double my_traj_start_time = local_data_.start_time_.toSec();
    src/ego-swarm-ros2/planner/ego_planner/src/planner_manager.cpp-397-        // double other_traj_start_time = swarm_trajs_buf_[drone_id].start_time_.toSec();
    --
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:898:    bool EGOReplanFSM::callEmergencyStop(Eigen::Vector3d stop_pos)
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-899-    {
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-900-        planner_manager_->EmergencyStop(stop_pos);
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-901-
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-902-        auto info = &planner_manager_->local_data_;
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-903-
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-904-        /* publish traj */
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-905-        traj_utils::msg::Bspline bspline;
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-906-        bspline.order = 3;
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-907-        bspline.start_time = info->start_time_;
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-908-        bspline.traj_id = info->traj_id_;
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-909-
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-910-        Eigen::MatrixXd pos_pts = info->position_traj_.getControlPoint();
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-911-        bspline.pos_pts.reserve(pos_pts.cols());
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-912-        for (int i = 0; i < pos_pts.cols(); ++i)
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-913-        {
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-914-            geometry_msgs::msg::Point pt;
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-915-            pt.x = pos_pts(0, i);
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-916-            pt.y = pos_pts(1, i);
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-917-            pt.z = pos_pts(2, i);
    src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp-918-            bspline.pos_pts.push_back(pt);
    -rw-rw-r-- 1 li li 71 Dec 15 16:14 /home/li/.ros/log/ego_planner_node_55694_1797322421609.log
    ✓ • 92ms

## Activity

    $ /usr/bin/python3 - <<'PY'
        from pyulog import ULog
        import numpy as np
        from datetime import datetime
        p='/home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/0/log/2026-12-15/08_14_34.ulg'
        u=ULog(p,['trajectory_setpoint','vehicle_local_position','timesync_status'])
        D={d.name:d.data for d in u.data_list if d.multi_id==0}
        s=D['timesync_status']; offset=np.median(s['estimated_offset'])/1e6
        trigger=1797322534.155640448
        sp=D['trajectory_setpoint']; lp=D['vehicle_local_position']; t=sp['timestamp']/1e6-offset
        for i in np.flatnonzero((t>trigger-.28)&(t<trigger+.6)):
         vals=lambda fields:[round(float(sp[k][i]),4) for k in fields]
         print(datetime.fromtimestamp(t[i]).isoformat(timespec='milliseconds'),round(t[i]-trigger,3), vals([f'position[{j}]' for j in range(3)]), vals([f'velocity[{j}]' for j in range(3)]))
        for dt in (0,.1,.6,.75,.82):
         i=np.argmin(abs(lp['timestamp']/1e6-offset-trigger-dt)); print('actual',dt,'horiz speed', round(float(np.hypot(lp['vx'][i],lp['vy'][i])),2),'xy',round(float(lp['x'][i]),2),round(float(lp['y'][i]),2))
        PY
        nl -ba ../gazebo_start/depth_gz_bridge.py | sed -n '29,40p'; nl -ba /home/li/.simulation-gazebo/models/x500_depth/model.sdf | head -23; cat /home/li/.ros/log/ego_planner_node_55694_1797322421609.log; rg -n 'TrajectorySetpoint|latest_planning_msg|offboard velocity' /home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py | tail -14
    2026-12-15T16:15:33.910 -0.245 [0.873, 4.1187, -0.9623] [-0.0612, 0.5061, -0.0106]
    2026-12-15T16:15:34.110 -0.045 [0.861, 4.2202, -0.9644] [-0.0589, 0.5087, -0.0101]
    2026-12-15T16:15:34.310 0.155 [0.8944, 4.1866, -0.9687] [0.0, 0.0, 0.0]
    2026-12-15T16:15:34.510 0.355 [0.8944, 4.1866, -0.9687] [0.0, 0.0, 0.0]
    2026-12-15T16:15:34.710 0.555 [0.8944, 4.1866, -0.9687] [0.0, 0.0, 0.0]
    actual 0 horiz speed 0.41 xy 0.88 4.21
    actual 0.1 horiz speed 0.34 xy 0.87 4.23
    actual 0.6 horiz speed 0.28 xy 0.84 4.34
    actual 0.75 horiz speed 0.04 xy 0.84 4.36
    actual 0.82 horiz speed 0.06 xy 0.85 4.35
        29        def depth_callback(self, msg):
        30            height = int(msg.height)
        31            width = int(msg.width)
        32            depth_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='passthrough')
        33            depth_data = msg.data
        34            depth_array = np.frombuffer(depth_data, dtype=np.float32).reshape((height, width))
        35            depth_msg = self.bridge.cv2_to_imgmsg(depth_array, encoding="32FC1")
        36            depth_msg.header = Header()
        37            depth_msg.header.stamp = self.get_clock().now().to_msg()
        38            depth_msg.header.frame_id = "odom"
        39            self.publisher.publish(depth_msg)
        40            # if not self.saved:
         1    <?xml version="1.0" encoding="UTF-8"?>
         2    <sdf version='1.9'>
         3      <model name='x500_depth'>
         4        <include merge='true'>
         5          <uri>x500</uri>
         6        </include>
         7        <include merge='true'>
         8          <uri>model://OakD-Lite</uri>
         9          <pose>.12 .03 .242 0 0 0</pose>
        10        </include>
        11        <joint name="CameraJoint" type="fixed">
        12          <parent>base_link</parent>
        13          <child>camera_link</child>
        14          <pose relative_to="base_link">.12 .03 .242 0 0 0</pose>
        15        </joint>
        16      </model>
        17    </sdf>
    [INFO] [1797322458.513425889] [rclcpp]: signal_handler(SIGINT/SIGTERM)
    324:                                    self.latest_planning_msg.velocity.z])
    334:        yaw_enu = self.latest_planning_msg.yaw
    336:        # msg.yaw = np.arccos(np.sin(self.latest_planning_msg.yaw))
    340:        msg = TrajectorySetpoint()
    342:        planning_position = np.array([self.latest_planning_msg.position.x,
    343:                                    self.latest_planning_msg.position.y,
    344:                                    self.latest_planning_msg.position.z])
    345:        planning_velocity = np.array([self.latest_planning_msg.velocity.x,
    346:                                    self.latest_planning_msg.velocity.y,
    347:                                    self.latest_planning_msg.velocity.z])
    372:        yaw_enu = self.latest_planning_msg.yaw
    374:        # msg.yaw = np.arccos(np.sin(self.latest_planning_msg.yaw))
    400:            if self.latest_planning_msg is None:
    411:                self.log_status("offboard velocity", self.offboard_log_interval)
    ✓ • 90ms

## Assistant

两次测试的结果可以区分开。**第一次飞机维持起飞驻留，符合状态机当前的逻辑。第二次跟踪链路已打通，EGO 在接近柱子时判定轨迹将进入占据区，尝试重规划失败，随后向 PX4 下发了停止设定值。**

### 第一次：没按 `o`，点了目标但没飞

PX4 ULog 显示，RViz 打开后的测试窗口里，飞机已经在 PX4 的 **Offboard 模式**，但收到的位置设定值始终是同一个起飞驻留点，高度约 **0.9 m**。区别在 Python 控制节点的 `t` 和 `o` 分支。`t` 持续发驻留点，`o` 才会转发 EGO 的轨迹。第一轮的规划日志只有退出记录，所以现有日志无法确认那次点击是否已经生成了轨迹。 [第一轮 PX4 ULog](/home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/0/log/2026-12-15/08_12_21.ulg) · [控制状态机](/home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py:376)

### 第二次：按了 `o`，跟踪过程中撞柱

我用 PX4 的时间同步数据对齐了 ROS 日志和 ULog。以下是本机时间。

| 时间 | 日志和飞行数据 |
|---|---|
| **16:15:25.863** | 控制节点开始输出 `offboard velocity`，PX4 收到的设定值开始移动。 |
| **16:15:34.155** | EGO 多次报轨迹起始控制点落在障碍区，重规划失败，触发 `emergency stop`。当时飞机水平速度约 **0.41 m/s**。 |
| **16:15:34.310** | ULog 首次采到固定位置、零速度的停止设定值。飞机在告警后仍向前移动了约 **0.15 m**。 |
| **16:15:34.977** | EGO 报出 `the drone is in obstacle`，随后多次重规划失败。 |

这里的 `time=0.150000` 是**按原轨迹计算，距第一个占据点约 0.15 秒**。它不是实际撞柱的时间。ULog 确认停止指令到达了 PX4，但现有记录无法确定物理接触的精确时刻，或柱子为何直到这么近才被纳入碰撞判断。 [控制日志](/home/li/.ros/log/python3_57150_1797322476276.log:4) · [规划告警](/home/li/.ros/log/ego_planner_node_57505_1797322500930.log:1) · [第二轮 PX4 ULog](/home/li/PX4-Autopilot/build/px4_sitl_default/rootfs/0/log/2026-12-15/08_14_34.ulg) · [碰撞检查代码](/home/li/sitl_proj/ego_ws/src/ego-swarm-ros2/planner/ego_planner/src/ego_replan_fsm.cpp:768)

### 接下来先查哪里

**先核对飞行中的柱子在膨胀地图里何时出现、位置是否对齐。** 源码里有两处值得验证。Gazebo 的相机相对 `base_link` 有 `(0.12, 0.03, 0.242) m` 的安装偏移，EGO 默认相机外参的平移是零，除非运行中收到外参覆盖。深度转发脚本还把原始图像时间戳替换成了转发时刻。这两处都可能影响深度图与位姿的对齐，尤其是飞机转向时。这轮日志缺少逐帧深度图和占据地图，暂时无法判定哪一处导致了本次撞柱。复测时同步记录深度图、MAVROS 里程计、膨胀点云和 `pos_cmd`，就能区分是柱子进图太晚、地图位置偏了，还是地图已经看见柱子但轨迹仍贴得太近。 [Gazebo 相机安装](/home/li/.simulation-gazebo/models/x500_depth/model.sdf:7) · [EGO 相机外参](/home/li/sitl_proj/ego_ws/src/ego-swarm-ros2/planner/plan_env/src/library/grid_map.cpp:133) · [深度图转发](/home/li/sitl_proj/gazebo_start/depth_gz_bridge.py:29)

还有一个日志容易误导：紧急停止的零速度设定值也走同一个转发分支，所以终端仍会打印 `offboard velocity`。**这行只表示节点在转发设定值，不能用来判断飞机还在前进。** 本次只分析了日志和源码，没有修改代码或参数。 [控制节点日志分支](/home/li/px4_ego/src/px4_ego_py/px4_ego_py/offboard_control_test.py:400)

## User

两种情况，一是相机位置是否对齐二是深度图和位姿是否对齐对不？

## Assistant

对，可以先查这两种对齐：

1. **空间对齐**：EGO 用的相机外参，是否和 Gazebo 里相机相对机身的**位置及朝向**一致。本地模型有安装偏移，EGO 默认外参的平移是零，需要确认运行时有没有被覆盖。
2. **时间对齐**：每一帧深度图，是否用了它**拍摄时刻**对应的机身位姿。你的转发脚本用转发时刻覆盖了原始时间戳，飞机转弯时，哪怕只错开一点，投影出来的柱子也可能偏移。

排查顺序可以是**固定机身看柱子，再原地转向看同一根柱子**。固定时就有偏差，先查外参。固定时基本对齐、转向时柱子漂移或重影，优先查时间同步，同时复核外参旋转。这两项是目前有代码线索的排查方向，撞柱根因还需要复测确认。

## User

我可以把当前与你codex的聊天记录导出吗？或者保留一些文件，用于另一台电脑上的codex进行读取和分析？

## Assistant

我会核对当前 Codex 的会话保存和恢复方式，并确认迁移这次仿真分析时需要带哪些文件。

## Activity

    Searched the web for site:developers.openai.com codex CLI resume sessions export ~/.codex/sessions session JSONL Codex

## Activity

    $ command -v codex; codex --version; codex resume --help | head -60; ls -d /home/li/.codex/sessions /home/li/.codex/archived_sessions; ls -d /home/li/.codex/sessions/2026/12/15; git -C /home/li/px4_ego status --short | head -24
    /home/li/.local/bin/codex
    codex-cli 0.164.0
    Resume a previous interactive session (picker by default; use --last to continue the most recent)
    
    Usage: codex resume [OPTIONS] [SESSION_ID] [PROMPT]
    
    Arguments:
      [SESSION_ID]
              Session id (UUID) or session name. UUIDs take precedence if it parses. If omitted, use
              --last to pick the most recent recorded session
    
      [PROMPT]
              Optional user prompt to start the session
    
    Options:
      -c, --config <key=value>
              Override a configuration value that would otherwise be loaded from `~/.codex/config.toml`.
              Use a dotted path (`foo.bar.baz`) to override nested values. The `value` portion is parsed
              as TOML. If it fails to parse as TOML, the raw string is used as a literal.
    
              Examples: - `-c model="o3"` - `-c 'sandbox_permissions=["disk-full-read-access"]'` - `-c
              shell_environment_policy.inherit=all`
    
          --last
              Continue the most recent session without showing the picker
    
          --all
              Show all sessions (disables cwd filtering and shows CWD column)
    
          --enable <FEATURE>
              Enable a feature (repeatable). Equivalent to `-c features.<name>=true`
    
          --disable <FEATURE>
              Disable a feature (repeatable). Equivalent to `-c features.<name>=false`
    
          --include-non-interactive
              Include non-interactive sessions in the resume picker and --last selection
    
          --remote <ADDR>
              Connect the TUI to a remote app server endpoint.
    
              Accepted forms: `ws://host:port`, `wss://host:port`, `unix://`, or `unix://PATH`.
    
          --remote-auth-token-env <ENV_VAR>
              Name of the environment variable containing the bearer token to send to a remote app
              server websocket
    
          --strict-config
              Error out when config.toml contains fields that are not recognized by this version of
              Codex
    
      -i, --image <FILE>...
              Optional image(s) to attach to the initial prompt
    
      -m, --model <MODEL>
              Model the agent should use
    
          --oss
              Use open-source provider
    
          --local-provider <OSS_PROVIDER>
              Specify which local provider to use (lmstudio or ollama). If not specified with --oss,
    /home/li/.codex/archived_sessions
    /home/li/.codex/sessions
    /home/li/.codex/sessions/2026/12/15
     M README.md
     D src/px4_auto_takeoff_offboard/launch/auto_takeoff_offboard.launch.py
     D src/px4_auto_takeoff_offboard/package.xml
     D src/px4_auto_takeoff_offboard/px4_auto_takeoff_offboard/__init__.py
     D src/px4_auto_takeoff_offboard/px4_auto_takeoff_offboard/auto_takeoff_offboard.py
     D src/px4_auto_takeoff_offboard/resource/px4_auto_takeoff_offboard
     D src/px4_auto_takeoff_offboard/setup.cfg
     D src/px4_auto_takeoff_offboard/setup.py
     D src/px4_ego_bringup/README.md
     D src/px4_ego_bringup/launch/offboard_with_keyboard.launch.py
     D src/px4_ego_bringup/package.xml
     D src/px4_ego_bringup/px4_ego_bringup/__init__.py
     D src/px4_ego_bringup/px4_ego_bringup/mode_key.py
     D src/px4_ego_bringup/resource/px4_ego_bringup
     D src/px4_ego_bringup/setup.cfg
     D src/px4_ego_bringup/setup.py
     M src/px4_ego_py/px4_ego_py/offboard_control_test.py
    ?? src/build/
    ?? src/install/
    ?? src/log/
    ✓ • 0ms

## Activity

    Opened https://developers.openai.com/codex/cli/reference

## Activity

    $ python3 - <<'PY'
        from pathlib import Path
        import json
        base=Path('/home/li/.codex/sessions/2026/12/15')
        marker='我可以把当前与你codex的聊天记录导出吗'
        for path in sorted(base.glob('*.jsonl'),key=lambda p:p.stat().st_mtime,reverse=True)[:12]:
            meta=None
            matched=False
            with path.open() as stream:
                for line in stream:
                    try:
                        item=json.loads(line)
                    except ValueError:
                        continue
                    data=item.get('payload',{})
                    if item.get('type')=='session_meta':
                        meta=data
                    if item.get('type')=='event_msg' and data.get('type')=='user_message' and marker in data.get('message',''):
                        matched=True
            if matched:
                print(path)
                print({k:meta.get(k) for k in ('id','cwd','cli_version','source')})
        PY
    ✓ • 0ms

## Activity

    Searched for '/export'

## Activity

    $ rg -l -F '我刚进行行了无人机px4的sitl仿真' /home/li/.codex/sessions/2026/12 /home/li/.codex/archived_sessions -g 'rollout-*.jsonl' | head -12; ls -lt /home/li/.codex/sessions/2026/12/15 | head -14
    /home/li/.codex/sessions/2026/12/15/rollout-2026-12-15T15-36-08-01a278a1-561d-7982-a21a-9ed68061a970.jsonl
    /home/li/.codex/sessions/2026/12/15/rollout-2026-12-15T15-36-08-01a278a1-55f2-7181-b7e0-7c318f180cce.jsonl
    total 2516
    -rw-rw-r-- 1 li li 1031496 Dec 15 16:29 rollout-2026-12-15T15-36-08-01a278a1-561d-7982-a21a-9ed68061a970.jsonl
    -rw-rw-r-- 1 li li 1178454 Dec 15 16:29 rollout-2026-12-15T15-36-08-01a278a1-55f2-7181-b7e0-7c318f180cce.jsonl
    -rw-rw-r-- 1 li li  206597 Dec 15 15:31 rollout-2026-12-15T15-28-51-01a2789a-a760-7a10-9751-c687532051f7.jsonl
    -rw-rw-r-- 1 li li  155266 Dec 15 15:31 rollout-2026-12-15T15-28-51-01a2789a-a784-73a2-84ac-e2d45bf2fa07.jsonl
    ✓ • 0ms

## Activity

    $ cat > SITL_HANDOFF.md <<'EOF'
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
        EOF
        wc -l SITL_HANDOFF.md
        git status --short -- SITL_HANDOFF.md
    40 SITL_HANDOFF.md
    ?? SITL_HANDOFF.md
    ✓ • 0ms

## Assistant

可以。**完整聊天用 `/export` 导出，换电脑继续排查就带上交接文档、源码和原始日志。**

### 导出当前聊天

等这条回复结束后，在 **Codex 的输入框**输入下面这行，保存为 Markdown。 [Codex 导出说明](https://learn.chatgpt.com/docs/developer-commands?surface=cli#export-a-conversation-with-export)

```text
/export codex_sitl_chat.md
```

### 在另一台电脑继续分析

我已经在当前工作区整理了 [SITL_HANDOFF.md](/home/li/sitl_proj/ego_ws/SITL_HANDOFF.md)。里面有两轮测试的结论、撞柱前后的时间线、相机外参与时间同步这两个待验证方向，以及需要复制的源码和日志路径。

把交接文档和清单里的文件放到新电脑的项目目录，再开一个 Codex 会话，发给它：

> 先读 `SITL_HANDOFF.md`，结合本地源码和日志继续排查第二轮撞柱。先验证相机外参和深度图与里程计的时间同步，区分已有证据和待验证的假设。

迁移时记得带上 `~/px4_ego` 和 EGO 工作区里的**本地未提交改动**。只重新克隆上游仓库，会缺少这次改过的控制节点和仿真配置。
