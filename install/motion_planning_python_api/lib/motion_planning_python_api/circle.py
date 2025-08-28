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
from geometry_msgs.msg import PoseStamped, Quaternion
from moveit.planning import MoveItPy
from moveit_msgs.srv import GetCartesianPath
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from control_msgs.action import FollowJointTrajectory
from builtin_interfaces.msg import Duration
from scipy.spatial.transform import Rotation as R
from rclpy.action import ActionClient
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

        # 创建笛卡尔路径服务客户端
        self.cartesian_client = self.create_client(GetCartesianPath, "/compute_cartesian_path")
        while not self.cartesian_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("等待 /compute_cartesian_path 服务启动...")

        # 创建轨迹执行器
        self.trajectory_executor = ActionClient(self, FollowJointTrajectory, "/arm_controller/follow_joint_trajectory")

        self.logger.info("GraspNode started, waiting for one /red_ball_pose ...")

    def plan_cartesian_path(self, waypoints, group_name, base_link, max_step=0.01, jump_threshold=2.0):
        """调用服务计算笛卡尔路径"""
        request = GetCartesianPath.Request()
        request.header.frame_id = base_link
        request.start_state.joint_state = self.get_current_joint_state()
        request.group_name = group_name
        request.link_name = ""  # 自动推断末端执行器
        request.waypoints = [wp.pose for wp in waypoints]
        request.max_step = max_step
        request.jump_threshold = jump_threshold
        request.avoid_collisions = True

        future = self.cartesian_client.call_async(request)
        rclpy.spin_until_future_complete(self, future)

        if future.result() is not None:
            response = future.result()
            return response.fraction, response.solution
        else:
            self.get_logger().error("服务调用失败")
            return 0.0, None

    def send_trajectory(self, joint_trajectory):
        self.get_logger().info("正在发送轨迹到控制器...")

        if not self.trajectory_executor.wait_for_server(timeout_sec=5.0):
            self.get_logger().error("控制器 action server 未启动！")
            return False

        goal_msg = FollowJointTrajectory.Goal()
        goal_msg.trajectory = joint_trajectory
        # 设置容忍时间
        goal_msg.goal_time_tolerance = Duration(sec=1)

        future = self.trajectory_executor.send_goal_async(goal_msg)
        rclpy.spin_until_future_complete(self, future)

        if not future.result():
            self.get_logger().error("目标被拒绝！")
            return False

        goal_handle = future.result()
        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future)

        if result_future.result().status == 4:  # SUCCEEDED
            self.get_logger().info("✅ 轨迹执行成功！")
            return True
        else:
            self.get_logger().error(f"❌ 轨迹执行失败，状态码: {result_future.result().status}")
            return False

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
        pre_grasp.pose.position.x = msg.pose.position.x - 0.15
        pre_grasp.pose.position.y = msg.pose.position.y
        pre_grasp.pose.position.z = msg.pose.position.z  -0.05# 上方15cm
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
        target.pose.position.x = msg.pose.position.x - 0.07
        target.pose.position.y = msg.pose.position.y 
        target.pose.position.z = msg.pose.position.z  -0.05 # 上方10cm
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
        del self.moveit
        # 5. 执行绕 X 轴的垂直圆周运动（在 YZ 平面）
        CIRCLE_CENTER = np.array([
            0.256,
            0.008 + 0.05,
            0.240
        ])
        RADIUS = 0.05           # 5cm 半径（圆周轨迹半径）
        NUM_POINTS = 30         # 圆周采样点数
        GROUP_NAME = "arm"      # 替换为你的规划组名
        BASE_LINK = "base_link"
        MAX_STEP = 0.01

        FIXED_ORIENTATION = target.pose.orientation

        START_ANGLE = np.pi  # 或 3.0 更平滑
        END_ANGLE = START_ANGLE + np.radians(60)  # 60 degrees

        waypoints = []
        for i in range(NUM_POINTS):
            theta = START_ANGLE + (END_ANGLE - START_ANGLE) * i / (NUM_POINTS - 1)
            x = CIRCLE_CENTER[0]  # X 固定（绕X轴旋转，X不变）
            y = CIRCLE_CENTER[1] + RADIUS * np.cos(theta)
            z = CIRCLE_CENTER[2] + RADIUS * np.sin(theta)

            wp = PoseStamped()
            wp.header.frame_id = BASE_LINK
            wp.pose.position.x = x
            wp.pose.position.y = y
            wp.pose.position.z = z
            wp.pose.orientation = Quaternion(
                x=FIXED_ORIENTATION.x,
                y=FIXED_ORIENTATION.y,
                z=FIXED_ORIENTATION.z,
                w=FIXED_ORIENTATION.w
            )
            waypoints.append(wp)

        self.logger.info(f"✅ 已生成最后四分之一圆弧路径点：{len(waypoints)} 个")

        fraction, trajectory_msg = self.plan_cartesian_path(
            waypoints=waypoints,
            group_name=GROUP_NAME,
            base_link=BASE_LINK,
            max_step=MAX_STEP,
            jump_threshold=2.0
        )

        if fraction >= 0.9:
            self.logger.info(f"✅ 笛卡尔路径规划成功，完成度: {fraction:.2f}")
            self.logger.info(f"📊 轨迹包含 {len(trajectory_msg.joint_trajectory.points)} 个点")

            joint_trajectory = JointTrajectory()
            joint_trajectory.joint_names = trajectory_msg.joint_trajectory.joint_names  # 复用
            joint_trajectory.points = trajectory_msg.joint_trajectory.points
            joint_trajectory.header.frame_id = BASE_LINK

            if self.send_trajectory(joint_trajectory):
                self.logger.info("🎉 圆周运动执行完成！")
            else:
                self.logger.error("❌ 轨迹执行失败，请检查控制器状态。")

        else:
            self.logger.error(f"❌ 圆周路径规划失败，完成度: {fraction:.2f}")

        # 6. 打开抓夹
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

        # 7. 返回初始位置
        self.gripper.set_start_state_to_current_state()
        self.gripper.set_goal_state(configuration_name="zero")
        plan_result = self.gripper.plan()
        if plan_result:
            self.logger.info("Going back to zero position ...")
            try:
                self.moveit.execute(plan_result.trajectory, controllers=CONTROLLERS)
                time.sleep(1.0)
            except Exception as e:
                self.logger.error(f"Failed to execute return trajectory: {str(e)}")
                self.shutdown_node("Return execution failed")
                return
        else:
            self.logger.error("Return planning failed")
            self.shutdown_node("Return planning failed")
            return

        # 8. 关闭节点
        self.shutdown_node("Grasp completed successfully")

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