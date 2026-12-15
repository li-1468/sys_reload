# State machine for state management and ego planner trajectory command publish
```
git clone https://github.com/DongnanHu6556/px4_ego.git
cd px4_ego
colcon build
source install/setup.bash
ros2 run px4_ego_py offboard_control_test
```
The controller starts in manual mode and prints the keyboard shortcuts once.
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

<img width="1830" height="1042" alt="takeoff_screenshot" src="https://github.com/user-attachments/assets/883905a2-4168-4a9b-98cc-df09a062ec74" />
