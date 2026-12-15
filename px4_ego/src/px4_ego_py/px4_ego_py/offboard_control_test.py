#!/usr/bin/env python3
############################################################################
#
#   Copyright (C) 2022 PX4 Development Team. All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions
# are met:
#
# 1. Redistributions of source code must retain the above copyright
#    notice, this list of conditions and the following disclaimer.
# 2. Redistributions in binary form must reproduce the above copyright
#    notice, this list of conditions and the following disclaimer in
#    the documentation and/or other materials provided with the
#    distribution.
# 3. Neither the name PX4 nor the names of its contributors may be
#    used to endorse or promote products derived from this software
#    without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
# "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
# LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS
# FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE
# COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT,
# INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING,
# BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS
# OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED
# AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
# LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN
# ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.
#
############################################################################

import math
import os
import select
import sys
import termios
import time
import tty
from contextlib import contextmanager

import rclpy
import numpy as np
from rclpy.node import Node
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSHistoryPolicy, QoSDurabilityPolicy
from px4_msgs.msg import OffboardControlMode, TrajectorySetpoint, VehicleStatus, VehicleLocalPosition, VehicleCommand, VehicleOdometry
from quadrotor_msgs.msg import PositionCommand
from std_msgs.msg import String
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


class OffboardControl(Node):

    def __init__(self):
        super().__init__('ego_pos_command_publisher')

        # QoS profiles
        qos_profile_pub = QoSProfile(
            reliability=QoSReliabilityPolicy.BEST_EFFORT,
            durability=QoSDurabilityPolicy.TRANSIENT_LOCAL,
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=10
        )
        qos_profile_sub = QoSProfile(
            reliability=QoSReliabilityPolicy.BEST_EFFORT,
            durability=QoSDurabilityPolicy.VOLATILE,
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=10
        )

        self.status_sub = self.create_subscription(
            VehicleStatus,
            'fmu/out/vehicle_status',
            self.vehicle_status_callback,
            qos_profile_sub)
        self.status_sub = self.create_subscription(
            VehicleStatus,
            'fmu/out/vehicle_status_v1',
            self.vehicle_status_callback,
            qos_profile_sub)
        self.vehicle_local_position_sub = self.create_subscription(
            VehicleLocalPosition, '/fmu/out/vehicle_local_position_v1', self.vehicle_local_position_callback, qos_profile_sub)
        self.vehicle_visual_odom_sub = self.create_subscription(
            VehicleOdometry, '/fmu/in/vehicle_visual_odometry', self.vehicle_visual_odom_callback, qos_profile_sub)
        self.planning_pos_cmd_sub = self.create_subscription(
            PositionCommand,'/drone_0_planning/pos_cmd', self.planning_pos_cmd_callback, qos_profile_sub)
        self.mode_cmd_sub = self.create_subscription(
            String, '/mode_key', self.mode_cmd_callback, qos_profile_sub)

        self.publisher_offboard_mode = self.create_publisher(OffboardControlMode, 'fmu/in/offboard_control_mode', qos_profile_pub)
        self.publisher_trajectory = self.create_publisher(TrajectorySetpoint, 'fmu/in/trajectory_setpoint', qos_profile_pub)
        self.publisher_vehicle_command = self.create_publisher(VehicleCommand, '/fmu/in/vehicle_command', qos_profile_pub)

        self.control_mode = 'm'
        self.last_status = None
        self.next_status_log_time = 0.0
        offboard_log_hz = self.declare_parameter('offboard_log_hz', 2.0).value
        if not math.isfinite(offboard_log_hz) or offboard_log_hz <= 0.0:
            raise ValueError('offboard_log_hz must be finite and greater than zero')
        self.offboard_log_interval = 1.0 / offboard_log_hz

        self.offboard_setpoint_counter = 0
        self.land_trigger_counter = 0
        self.vehicle_local_position = VehicleLocalPosition()
        self.vehicle_visual_odom = VehicleOdometry()
        self.vehicle_status = VehicleStatus()

        timer_period = 0.02  # seconds
        self.timer = self.create_timer(timer_period, self.cmdloop_callback)
        self.dt = timer_period
        self.nav_state = VehicleStatus.NAVIGATION_STATE_MAX
        self.arming_state = VehicleStatus.ARMING_STATE_DISARMED
        self.vehicle_local_position_received = False
        self.vehicle_visual_odom_received = False
        self.takeoff_hover_des_set = False
        self.offboard_hover_des_set = False
        self.hover_setpoint = TrajectorySetpoint()
        # Note: no parameter callbacks are used to prevent sudden inflight changes of radii and omega
        # which would result in large discontinuities in setpoints
        self.theta = 0.0
        self.latest_planning_msg = None
        self.ros_to_fmu = np.array([
            [0, 1, 0],
            [1, 0, 0],
            [0, 0, -1]
        ])
    def quaternion_to_yaw(self, w, x, y, z):
        # yaw (Z axis rotation)
        siny_cosp = 2 * (w * z + x * y)
        cosy_cosp = 1 - 2 * (y * y + z * z)
        return math.atan2(siny_cosp, cosy_cosp)

    def vehicle_status_callback(self, msg):
        # TODO: handle NED->ENU transformation
        # print("NAV_STATUS: ", msg.nav_state)
        # print("  - offboard status: ", VehicleStatus.NAVIGATION_STATE_OFFBOARD)
        self.nav_state = msg.nav_state
        self.arming_state = msg.arming_state
        self.vehicle_status = msg
    
    def vehicle_visual_odom_callback(self, msg):
        self.vehicle_visual_odom = msg
        self.vehicle_visual_odom_received = True

    def planning_pos_cmd_callback(self, msg):
        self.latest_planning_msg = msg

    def vehicle_local_position_callback(self, vehicle_local_position):
        """Callback function for vehicle_local_position topic subscriber."""
        self.vehicle_local_position = vehicle_local_position
        self.vehicle_local_position_received = True
    
    def mode_cmd_callback(self, msg):
        self.set_control_mode(msg.data)

    def set_control_mode(self, key):
        if len(key) == 1 and key in MODE_KEYS:
            self.control_mode = key

    def log_status(self, status, repeat_interval=None):
        now = time.monotonic()
        status_changed = status != self.last_status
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
    
    def publish_offboard_control_heartbeat_signal(self):
        """Publish the offboard control mode."""
        msg = OffboardControlMode()
        msg.position = True
        msg.velocity = False
        msg.acceleration = False
        msg.attitude = False
        msg.body_rate = False
        msg.timestamp = int(self.get_clock().now().nanoseconds / 1000)
        self.publisher_offboard_mode.publish(msg)

    def engage_offboard_mode(self):
        """Switch to offboard mode."""
        self.publish_vehicle_command(
            VehicleCommand.VEHICLE_CMD_DO_SET_MODE, param1=1.0, param2=6.0)
    
    def enter_position_mode(self):
        """Exit offboard mode and switch to position mode."""
        self.publish_vehicle_command(
            VehicleCommand.VEHICLE_CMD_DO_SET_MODE,
            param1=1.0,   # 1 = custom mode
            param2=4.0    # 4 = POSITION mode
        )
        self.get_logger().info("Exiting OFFBOARD mode → Switching to POSITION mode")
    
    def arm(self):
        """Send an arm command to the vehicle."""
        self.publish_vehicle_command(
            VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM, param1=1.0)

    def takeoff(self):
        """Takeoff to a specified altitude (default 1m)."""
        self.publish_vehicle_command(VehicleCommand.VEHICLE_CMD_NAV_TAKEOFF, param7=-1.0)
        self.get_logger().info(f"Taking off to 1.0 meters")
    
    def land(self):
        """Switch to land mode."""
        self.publish_vehicle_command(VehicleCommand.VEHICLE_CMD_NAV_LAND)

    def disarm(self):
        """Send a disarm command to the vehicle."""
        self.publish_vehicle_command(
            VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM, param1=0.0)
    
    def publish_vehicle_command(self, command, **params) -> None:
        """Publish a vehicle command."""
        msg = VehicleCommand()
        msg.command = command
        msg.param1 = params.get("param1", 0.0)
        msg.param2 = params.get("param2", 0.0)
        msg.param3 = params.get("param3", 0.0)
        msg.param4 = params.get("param4", 0.0)
        msg.param5 = params.get("param5", 0.0)
        msg.param6 = params.get("param6", 0.0)
        msg.param7 = params.get("param7", 0.0)
        msg.target_system = 1
        msg.target_component = 1
        msg.source_system = 1
        msg.source_component = 1
        msg.from_external = True
        msg.timestamp = int(self.get_clock().now().nanoseconds / 1000)
        self.publisher_vehicle_command.publish(msg)

    def position_msg_pub(self):
        msg = TrajectorySetpoint()
        if (self.vehicle_local_position_received and not self.vehicle_visual_odom_received):
            if not self.takeoff_hover_des_set:
                self.hover_setpoint.position[0] = self.vehicle_local_position.x 
                self.hover_setpoint.position[1] = self.vehicle_local_position.y 
                self.hover_setpoint.position[2] = -0.9
                self.hover_setpoint.yaw = self.vehicle_local_position.heading
                self.takeoff_hover_des_set = True
            if self.takeoff_hover_des_set:
                msg.position = self.hover_setpoint.position
                msg.yaw = self.hover_setpoint.yaw
        elif (self.vehicle_visual_odom_received):
            if not self.takeoff_hover_des_set:
                self.hover_setpoint.position[0] = self.vehicle_visual_odom.position[0]
                self.hover_setpoint.position[1] = self.vehicle_visual_odom.position[1]
                self.hover_setpoint.position[2] = -0.9
                q_att = self.vehicle_visual_odom.q
                self.hover_setpoint.yaw = self.quaternion_to_yaw(q_att[0],q_att[1],q_att[2],q_att[3])
                self.takeoff_hover_des_set = True
            if self.takeoff_hover_des_set:
                msg.position = self.hover_setpoint.position
                msg.yaw = self.hover_setpoint.yaw
        msg.timestamp = int(self.get_clock().now().nanoseconds / 1000)
        self.publisher_trajectory.publish(msg)
    
    # VehicleLocalPosition /fmu/out/vehicle_local_position_v1 for simulation
    # VehicleOdometry /fmu/in/vehicle_visual_odometry for real experiment
    def hover_cmd_pub(self):
        msg = TrajectorySetpoint()
        if (self.vehicle_local_position_received and not self.vehicle_visual_odom_received):
            if not self.offboard_hover_des_set:
                self.hover_setpoint.position[0] = self.vehicle_local_position.x
                self.hover_setpoint.position[1] = self.vehicle_local_position.y
                self.hover_setpoint.position[2] = self.vehicle_local_position.z
                self.hover_setpoint.yaw = self.vehicle_local_position.heading
                self.offboard_hover_des_set = True
            if self.offboard_hover_des_set:
                msg.position = self.hover_setpoint.position
                msg.yaw = self.hover_setpoint.yaw
        elif (self.vehicle_visual_odom_received):
            if not self.offboard_hover_des_set:
                self.hover_setpoint.position[0] = self.vehicle_visual_odom.position[0]
                self.hover_setpoint.position[1] = self.vehicle_visual_odom.position[1]
                self.hover_setpoint.position[2] = self.vehicle_visual_odom.position[2]
                q_att = self.vehicle_visual_odom.q
                self.hover_setpoint.yaw = self.quaternion_to_yaw(q_att[0],q_att[1],q_att[2],q_att[3])
                self.offboard_hover_des_set = True
            if self.offboard_hover_des_set:
                msg.position = self.hover_setpoint.position
                msg.yaw = self.hover_setpoint.yaw
        msg.timestamp = int(self.get_clock().now().nanoseconds / 1000)
        self.publisher_trajectory.publish(msg)
    
    def ego_cmd_pub(self):
        msg = TrajectorySetpoint()
        msg.timestamp = int(self.get_clock().now().nanoseconds / 1000)
        planning_position = np.array([self.latest_planning_msg.position.x, 
                                    self.latest_planning_msg.position.y, 
                                    self.latest_planning_msg.position.z])
        planning_velocity = np.array([self.latest_planning_msg.velocity.x,
                                    self.latest_planning_msg.velocity.y,
                                    self.latest_planning_msg.velocity.z])
        inv_ros_to_fmu = np.linalg.inv(self.ros_to_fmu)
        planning_position = inv_ros_to_fmu @ planning_position
        planning_velocity = inv_ros_to_fmu @ planning_velocity
        msg.position[0] = planning_position[0]
        msg.position[1] = planning_position[1]
        msg.position[2] = planning_position[2]
        msg.velocity[0] = planning_velocity[0]
        msg.velocity[1] = planning_velocity[1]
        msg.velocity[2] = planning_velocity[2]
        yaw_enu = self.latest_planning_msg.yaw
        msg.yaw = np.arctan2(np.cos(yaw_enu),np.sin(yaw_enu))
        # msg.yaw = np.arccos(np.sin(self.latest_planning_msg.yaw))
        self.publisher_trajectory.publish(msg)
    
    def ego_vel_cmd_pub(self):
        msg = TrajectorySetpoint()
        msg.timestamp = int(self.get_clock().now().nanoseconds / 1000)
        planning_position = np.array([self.latest_planning_msg.position.x, 
                                    self.latest_planning_msg.position.y, 
                                    self.latest_planning_msg.position.z])
        planning_velocity = np.array([self.latest_planning_msg.velocity.x,
                                    self.latest_planning_msg.velocity.y,
                                    self.latest_planning_msg.velocity.z])
        inv_ros_to_fmu = np.linalg.inv(self.ros_to_fmu)
        planning_position = inv_ros_to_fmu @ planning_position
        planning_velocity = inv_ros_to_fmu @ planning_velocity
        # msg.position[0] = planning_position[0]
        # msg.position[1] = planning_position[1]
        # msg.position[2] = planning_position[2]
        # msg.velocity[0] = planning_velocity[0]
        # msg.velocity[1] = planning_velocity[1]
        # msg.velocity[2] = planning_velocity[2]
        current_position = np.array([0.0, 0.0, 0.0])
        if (self.vehicle_local_position_received and not self.vehicle_visual_odom_received):
            current_position[0] = self.vehicle_local_position.x
            current_position[1] = self.vehicle_local_position.y
            current_position[2] = self.vehicle_local_position.z
        elif (self.vehicle_visual_odom_received):
            current_position[0] = self.vehicle_visual_odom.position[0]
            current_position[1] = self.vehicle_visual_odom.position[1]
            current_position[2] = self.vehicle_visual_odom.position[2]
        msg.position[0] = float('nan')
        msg.position[1] = float('nan')
        msg.position[2] = float('nan')
        msg.velocity[0] = 0.98* (planning_position[0] - current_position[0]) + planning_velocity[0]
        msg.velocity[1] = 0.98* (planning_position[1] - current_position[1]) + planning_velocity[1]
        msg.velocity[2] = 1.00* (planning_position[2] - current_position[2]) + planning_velocity[2]
        yaw_enu = self.latest_planning_msg.yaw
        msg.yaw = np.arctan2(np.cos(yaw_enu),np.sin(yaw_enu))
        # msg.yaw = np.arccos(np.sin(self.latest_planning_msg.yaw))
        self.publisher_trajectory.publish(msg)

    def cmdloop_callback(self):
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
        with keyboard_input() as keyboard:
            offboard_control = OffboardControl()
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


if __name__ == '__main__':
    main()
