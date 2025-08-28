#!/usr/bin/env python3
"""
grasp_node.py
实时订阅 /red_ball_pose，用 MoveItPy 规划并执行一次抓取、拧开门把手，完成后回零并停止程序
"""

import time
import rclpy
import numpy as np
from rclpy.node import Node
from rclpy.logging import get_logger
from geometry_msgs.msg import PoseStamped
from moveit.planning import MoveItPy
from moveit.core.robot_state import RobotState
from tf_transformations import quaternion_multiply, quaternion_from_euler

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

        # 订阅视觉结果（仅处理一次）
        self.subscription = self.create_subscription(
            PoseStamped, '/red_ball_pose', self.pose_cb, 10)

        # 缓存上一次目标
        self.last_pose = None
        self.last_plan_stamp = self.get_clock().now()

        self.logger.info("GraspNode started, waiting for one /red_ball_pose ...")

    def pose_cb(self, msg: PoseStamped):
        """收到视觉目标后执行一次抓取、拧把手并回零"""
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

        # ---------- 1. 移动到预抓取位置（目标上方15cm） ----------
        pre_grasp = PoseStamped()
        pre_grasp.header.frame_id = BASE_FRAME
        pre_grasp.pose.position.x = msg.pose.position.x - 0.15
        pre_grasp.pose.position.y = msg.pose.position.y
        pre_grasp.pose.position.z = msg.pose.position.z - 0.05
        pre_grasp.pose.orientation = msg.pose.orientation

        self.arm.set_start_state_to_current_state()
        self.arm.set_goal_state(pose_stamped_msg=pre_grasp, pose_link=EE_LINK)
        plan_result = self.arm.plan()
        if plan_result:
            self.logger.info("Moving to pre-grasp position ...")
            try:
                self.moveit.execute(plan_result.trajectory, controllers=CONTROLLERS)
                time.sleep(1.0)
            except Exception as e:
                self.logger.error(f"Pre-grasp execution failed: {str(e)}")
                self.shutdown_node("Pre-grasp execution failed")
                return
        else:
            self.logger.error("Pre-grasp planning failed")
            self.shutdown_node("Pre-grasp planning failed")
            return

        # ---------- 2. 打开抓夹 ----------
        self.gripper.set_start_state_to_current_state()
        self.gripper.set_goal_state(configuration_name="open")
        plan_result = self.gripper.plan()
        if plan_result:
            self.logger.info("Opening gripper ...")
            try:
                self.moveit.execute(plan_result.trajectory, controllers=CONTROLLERS)
                time.sleep(1.0)
            except Exception as e:
                self.logger.error(f"Gripper open execution failed: {str(e)}")
                self.shutdown_node("Gripper open execution failed")
                return
        else:
            self.logger.error("Gripper open planning failed")
            self.shutdown_node("Gripper open planning failed")
            return

        # ---------- 3. 移动到抓取位置 ----------
        target = PoseStamped()
        target.header.frame_id = BASE_FRAME
        target.pose.position.x = msg.pose.position.x - 0.07
        target.pose.position.y = msg.pose.position.y
        target.pose.position.z = msg.pose.position.z - 0.05
        target.pose.orientation = msg.pose.orientation

        self.arm.set_start_state_to_current_state()
        self.arm.set_goal_state(pose_stamped_msg=target, pose_link=EE_LINK)
        plan_result = self.arm.plan()
        if plan_result:
            self.logger.info("Moving to grasp position ...")
            try:
                self.moveit.execute(plan_result.trajectory, controllers=CONTROLLERS)
                time.sleep(1.0)
            except Exception as e:
                self.logger.error(f"Grasp execution failed: {str(e)}")
                self.shutdown_node("Grasp execution failed")
                return
        else:
            self.logger.error("Grasp planning failed")
            self.shutdown_node("Grasp planning failed")
            return

        # ---------- 4. 关闭抓夹 ----------
        self.gripper.set_start_state_to_current_state()
        self.gripper.set_goal_state(configuration_name="close")
        plan_result = self.gripper.plan()
        if plan_result:
            self.logger.info("Closing gripper ...")
            try:
                self.moveit.execute(plan_result.trajectory, controllers=CONTROLLERS)
                time.sleep(1.0)
            except Exception as e:
                self.logger.error(f"Gripper close execution failed: {str(e)}")
                self.shutdown_node("Gripper close execution failed")
                return
        else:
            self.logger.error("Gripper close planning failed")
            self.shutdown_node("Gripper close planning failed")
            return

# ---------- 5. 拧开门把手（绕末端X轴旋转90°） ----------
# ---------- 5. 拧开门把手（绕末端X轴旋转90°） ----------
        from moveit_msgs.srv import GetCartesianPath
        from geometry_msgs.msg import Pose
        import math
        from tf_transformations import quaternion_multiply, quaternion_from_euler

        self.arm.set_start_state_to_current_state()
        try:
            client = self.create_client(GetCartesianPath, '/compute_cartesian_path')
            if not client.wait_for_service(timeout_sec=2.0):
                self.logger.error("compute_cartesian_path service not available")
                self.shutdown_node("Cannot access compute_cartesian_path service")
                return
            else:
                self.logger.info("start circle ...")  

            waypoints = []
            radius = 0.05  # 轨迹半径（门把手的半径，单位 m）
            steps = 10
            angle = math.radians(45)  # 总共旋转 45°

            for i in range(steps):
                fraction = (i + 1) / steps
                theta = fraction * angle

                # ---- 旋转 ----
                q_rot = quaternion_from_euler(theta, 0, 0)  # 绕X轴旋转
                q_new = quaternion_multiply(
                    [target.pose.orientation.x,
                    target.pose.orientation.y,
                    target.pose.orientation.z,
                    target.pose.orientation.w],
                    q_rot
                )

                # ---- 平移（圆弧运动）----
                p = Pose()
                p.position.x = target.pose.position.x
                p.position.y = target.pose.position.y + radius * math.sin(theta)
                p.position.z = target.pose.position.z - radius * (1 - math.cos(theta))

                p.orientation.x = q_new[0]
                p.orientation.y = q_new[1]
                p.orientation.z = q_new[2]
                p.orientation.w = q_new[3]

                waypoints.append(p)

            req = GetCartesianPath.Request()
            req.header.frame_id = BASE_FRAME
            req.group_name = GROUP_NAME
            req.link_name = EE_LINK
            req.waypoints = waypoints
            req.max_step = 0.01
            req.jump_threshold = 0.0

            # ✅ 同步调用
            result = client.call(req)
            if result is None or not result.solution.joint_trajectory.points:
                self.logger.error("Failed to compute Cartesian path")
                self.shutdown_node("Cartesian path planning failed")
                return

            plan = result.solution
            self.logger.info("Executing handle rotation trajectory ...")
            try:
                self.moveit.execute(plan.trajectory, controllers=CONTROLLERS)
                time.sleep(1.0)
            except Exception as e:
                self.logger.error(f"Handle rotation failed: {str(e)}")
                self.shutdown_node("Handle rotation execution failed")
                return

            # ---------- 6. 打开夹爪 ----------
            self.gripper.set_start_state_to_current_state()
            self.gripper.set_goal_state(configuration_name="open")
            plan_result = self.gripper.plan()
            if plan_result:
                try:
                    self.moveit.execute(plan_result.trajectory, controllers=CONTROLLERS)
                    self.logger.info("✅ 夹爪已打开")
                    time.sleep(1.0)
                except Exception as e:
                    self.logger.error(f"Gripper open execution failed: {str(e)}")
                    self.shutdown_node("Gripper open execution failed")
                    return
            else:
                self.logger.error("Gripper open planning failed")
                self.shutdown_node("Gripper open planning failed")
                return

            # ---------- 7. 返回零位姿 ----------
            self.logger.info("🔙 返回初始位置...")
            self.arm.set_start_state_to_current_state()
            self.arm.set_named_target("zero")
            plan_result = self.arm.plan()
            if plan_result:
                try:
                    self.moveit.execute(plan_result.trajectory, controllers=CONTROLLERS)
                    self.logger.info("✅ 已回到零位姿")
                except Exception as e:
                    self.logger.error(f"Return to zero execution failed: {str(e)}")
            else:
                self.logger.error("回零规划失败")

            # ---------- 8. 关闭节点 ----------
            self.shutdown_node("Grasp and handle rotation completed successfully")

        except Exception as e:
            self.logger.error(f"Handle rotation failed: {str(e)}")
            self.shutdown_node("Handle rotation execution failed")
            return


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