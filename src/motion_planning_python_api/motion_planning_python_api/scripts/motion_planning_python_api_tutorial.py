#!/usr/bin/env python3
"""
grasp_node.py
实时订阅 /red_ball_pose，用 MoveItPy 规划并执行一次抓取，完成后返回 zero 并停止程序
"""

import time
import rclpy
import numpy as np
from rclpy.node import Node
from rclpy.logging import get_logger
from geometry_msgs.msg import PoseStamped
from moveit.planning import MoveItPy
from moveit.core.robot_state import RobotState
import time
from piper_sdk import * 

# -------------------- 参数 --------------------
GROUP_NAME = "arm"            # SRDF <group name="arm">
EE_LINK   = "link6"           # 末端 link
BASE_FRAME = "base_link"
GRIPPER_GROUP = "gripper"     # SRDF <group name="gripper">
PLANNING_TIME = 5.0           # 规划时间（秒）
POSE_TOLERANCE = 0.05         # 位置容差（米）
ORIENTATION_TOLERANCE = 0.1   # 姿态容差（弧度）
CONTROLLERS = []              # 可根据 moveit_controllers.yaml 设置控制器名称
# --------------------------------------------

class GraspNode(Node):
    def __init__(self):
        super().__init__('grasp_node')

        # MoveItPy
        self.moveit = MoveItPy(node_name="moveit_py_grasp")
        self.arm = self.moveit.get_planning_component(GROUP_NAME)
        self.gripper = self.moveit.get_planning_component(GRIPPER_GROUP)
        self.logger = get_logger("grasp_node")

        # 设置规划参数
        # 注意：MoveItPy 可能通过规划器配置设置容差和时间
        # self.arm.set_planning_time(PLANNING_TIME)  # 如果支持此方法

        # 订阅视觉结果（仅处理一次）
        self.subscription = self.create_subscription(
            PoseStamped, '/red_ball_pose', self.pose_cb, 10)

        # 缓存上一次目标
        self.last_pose = None
        self.last_plan_stamp = self.get_clock().now()

        self.logger.info("GraspNode started, waiting for one /red_ball_pose ...")

    def pose_cb(self, msg: PoseStamped):
        """收到视觉目标后执行一次抓取并退出"""
        now = self.get_clock().now()

        # 简单防抖：距离变化>1 cm 或 2 秒未更新
        if self.last_pose:
            dx = msg.pose.position.x - self.last_pose.position.x
            dy = msg.pose.position.y - self.last_pose.position.y
            dz = msg.pose.position.z - self.last_pose.position.z
            if np.linalg.norm([dx, dy, dz]) < 0.01 and (now - self.last_plan_stamp).nanoseconds < 2e9:
                return

        self.last_pose = msg.pose
        self.last_plan_stamp = now
        self.logger.info(f"New target: {msg.pose.position}")

        # 取消订阅以确保只执行一次
        self.subscription.destroy()
        self.logger.info("Unsubscribed from /red_ball_pose to perform single grasp")

        # 设置起始状态
        self.arm.set_start_state_to_current_state()

        # 打印当前关节状态以调试 joint5
        current_state = self.arm.get_start_state()
        self.logger.info(f"Current joint state: {current_state.joint_positions}")

        # 打印目标位姿以便调试
        self.logger.info(f"Target pose: x={msg.pose.position.x:.3f}, y={msg.pose.position.y:.3f}, z={msg.pose.position.z:.3f}")
        self.logger.info(f"Target orientation: x={msg.pose.orientation.x:.3f}, y={msg.pose.orientation.y:.3f}, z={msg.pose.orientation.z:.3f}, w={msg.pose.orientation.w:.3f}")

        # 1. 移动到预抓取位置（目标上方15cm）
        pre_grasp = PoseStamped()
        pre_grasp.header.frame_id = BASE_FRAME
        pre_grasp.pose.position.x = msg.pose.position.x
        pre_grasp.pose.position.y = msg.pose.position.y
        pre_grasp.pose.position.z = msg.pose.position.z + 0.15  # 上方15cm
        pre_grasp.pose.orientation = msg.pose.orientation
        self.logger.info(f"Pre-grasp pose: x={pre_grasp.pose.position.x:.3f}, y={pre_grasp.pose.position.y:.3f}, z={pre_grasp.pose.position.z:.3f}")

        self.arm.set_goal_state(pose_stamped_msg=pre_grasp, pose_link=EE_LINK)
        plan_result = self.arm.plan()
        if plan_result:
            self.logger.info("Moving to pre-grasp position ...")
            try:
                self.moveit.execute(plan_result.trajectory, controllers=CONTROLLERS)
                time.sleep(1.0)
            except Exception as e:
                self.logger.error(f"Failed to execute pre-grasp trajectory: {str(e)}")
                self.shutdown_node("Pre-grasp execution failed")
                return
        else:
            self.logger.error("Pre-grasp planning failed")
            self.shutdown_node("Pre-grasp planning failed")
            return

        # 2. 打开抓夹
        self.gripper.set_start_state_to_current_state()
        self.gripper.set_goal_state(configuration_name="open")
        plan_result = self.gripper.plan()
        if plan_result:
            self.logger.info("Opening gripper ...")
            try:
                self.moveit.execute(plan_result.trajectory, controllers=CONTROLLERS)
                time.sleep(1.0)
            except Exception as e:
                self.logger.error(f"Failed to execute gripper open trajectory: {str(e)}")
                self.shutdown_node("Gripper open execution failed")
                return
        else:
            self.logger.error("Gripper open planning failed")
            self.shutdown_node("Gripper open planning failed")
            return

        # 3. 移动到目标位置
        target = PoseStamped()
        target.header.frame_id = BASE_FRAME
        target.pose.position.x = msg.pose.position.x
        target.pose.position.y = msg.pose.position.y
        target.pose.position.z = msg.pose.position.z + 0.1  # 上方10cm
        target.pose.orientation = msg.pose.orientation
        self.arm.set_goal_state(pose_stamped_msg=target, pose_link=EE_LINK)
        plan_result = self.arm.plan()
        if plan_result:
            self.logger.info("Moving to grasp position ...")
            try:
                self.moveit.execute(plan_result.trajectory, controllers=CONTROLLERS)
                time.sleep(1.0)
            except Exception as e:
                self.logger.error(f"Failed to execute grasp trajectory: {str(e)}")
                self.shutdown_node("Grasp execution failed")
                return
        else:
            self.logger.error("Grasp planning failed")
            self.shutdown_node("Grasp planning failed")
            return

        # 4. 关闭抓夹
        self.gripper.set_start_state_to_current_state()
        self.gripper.set_goal_state(configuration_name="close")
        plan_result = self.gripper.plan()
        if plan_result:
            self.logger.info("Closing gripper ...")
            try:
                self.moveit.execute(plan_result.trajectory, controllers=CONTROLLERS)
                time.sleep(1.0)
            except Exception as e:
                self.logger.error(f"Failed to execute gripper close trajectory: {str(e)}")
                self.shutdown_node("Gripper close execution failed")
                return
        else:
            self.logger.error("Gripper close planning failed")
            self.shutdown_node("Gripper close planning failed")
            return

        # 5. 回到起始位置
        self.arm.set_start_state_to_current_state()
        self.arm.set_goal_state(configuration_name="zero")
        plan_result = self.arm.plan()
        if plan_result:
            self.logger.info("Returning to zero position ...")
            try:
                self.moveit.execute(plan_result.trajectory, controllers=CONTROLLERS)
                time.sleep(1.0)
                self.logger.info("Grasp sequence completed, shutting down...")
                self.shutdown_node("Grasp sequence completed successfully")
            except Exception as e:
                self.logger.error(f"Failed to execute return to zero trajectory: {str(e)}")
                self.shutdown_node("Return to zero execution failed")
                return
        else:
            self.logger.error("Return to zero planning failed")
            self.shutdown_node("Return to zero planning failed")

    def shutdown_node(self, reason):
        """优雅关闭节点"""
        self.logger.info(f"Shutting down node: {reason}")
        self.destroy_node()
        rclpy.shutdown()

def main():
    rclpy.init()
    node = GraspNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.logger.info("Node interrupted by user")
        node.shutdown_node("User interrupt")
    except Exception as e:
        node.logger.error(f"Unexpected error: {str(e)}")
        node.shutdown_node("Unexpected error")

if __name__ == "__main__":
    main()