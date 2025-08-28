#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CameraInfo
from cv_bridge import CvBridge
import cv2
import numpy as np
import message_filters
import tf_transformations
import tf2_ros
from geometry_msgs.msg import TransformStamped
from geometry_msgs.msg import PoseStamped
from scipy.spatial.transform import Rotation as R
class DebugRedBall(Node):
    def __init__(self):
        super().__init__('debug_red_ball')

        # 初始化订阅者
        rgb_sub = message_filters.Subscriber(self, Image,
                                            '/ascamera_hp60c/camera_publisher/rgb0/image')
        depth_sub = message_filters.Subscriber(self, Image,
                                              '/ascamera_hp60c/camera_publisher/depth0/image_raw')
        info_sub = message_filters.Subscriber(self, CameraInfo,
                                             '/ascamera_hp60c/camera_publisher/rgb0/camera_info')
        self.target_pub = self.create_publisher(PoseStamped, '/red_ball_pose', 10)
        # 时间同步器
        ts = message_filters.ApproximateTimeSynchronizer(
            [rgb_sub, depth_sub, info_sub], queue_size=10, slop=0.05)
        ts.registerCallback(self.cb)

        # 初始化 CvBridge
        self.bridge = CvBridge()
        self.cnt = 0

        # 初始化 TF2 监听器
        self.tf_buffer = tf2_ros.Buffer()
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer, self)

        self.get_logger().info("Node started, waiting for synchronized RGB+Depth+Info...")

    def cb(self, rgb_msg, depth_msg, info_msg):
        self.cnt += 1
        self.get_logger().info(f"Synced frame #{self.cnt}")

        # 转换图像消息
        rgb = self.bridge.imgmsg_to_cv2(rgb_msg, 'bgr8')
        depth = self.bridge.imgmsg_to_cv2(depth_msg, 'passthrough')

        # 红色阈值
        hsv = cv2.cvtColor(rgb, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, (0, 120, 70), (10, 255, 255)) + \
               cv2.inRange(hsv, (170, 120, 70), (180, 255, 255))

        # 统计红色像素
        n = cv2.countNonZero(mask)
        self.get_logger().info(f"Red pixels: {n}")

        # 显示调试图像
        cv2.imshow("rgb", rgb)
        cv2.imshow("mask", mask)
        cv2.waitKey(1)

        # 找最大轮廓
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            self.get_logger().info("No contour found.")
            return
        c = max(contours, key=cv2.contourArea)
        area = cv2.contourArea(c)
        self.get_logger().info(f"Largest contour area: {area}")
        if area < 100:
            self.get_logger().info("Area too small → skip.")
            return

        # 计算轮廓中心
        M = cv2.moments(c)
        u, v = int(M['m10'] / M['m00']), int(M['m01'] / M['m00'])
        self.get_logger().info(f"Pixel (u,v) = ({u}, {v})")

        # 深度检查
        z = depth[v, u] * 0.001  # 假设深度单位为毫米
        self.get_logger().info(f"Depth at (u,v) = {z:.3f} m")
        if np.isnan(z) or z <= 0:
            self.get_logger().info("Depth invalid.")
            return

        # 反投影到相机坐标系
        K = np.array(info_msg.k).reshape(3, 3)
        x = (u - K[0, 2]) * z / K[0, 0]
        y = (v - K[1, 2]) * z / K[1, 1]
        self.get_logger().info(f"[camera]  x={x:.3f}  y={y:.3f}  z={z:.3f}")

        # 手眼变换：camera → end_link
        # 标定外参：平移
        t = np.array([-0.07195341675102315,
                      0.025817036108230516,
                      0.03369722080740524])

        # 标定外参：四元数 (x, y, z, w)
        q = np.array([-0.132084952642717,
                      0.12499996987395434,
                      -0.6703003877451323,
                      0.7194622735109929])

        # 构造 4×4 齐次变换矩阵（相机到末端）
        T_cam2end = tf_transformations.quaternion_matrix(q)  # 旋转部分
        T_cam2end[:3, 3] = t                                # 平移部分

        # 相机系点齐次化并变换到末端坐标系
        p_cam = np.array([x, y, z, 1.0])
        p_end = T_cam2end @ p_cam

        self.get_logger().info(f"[end_link]  x={p_end[0]:.3f}  "
                               f"y={p_end[1]:.3f}  z={p_end[2]:.3f}")

        # 转换到 base_link
        try:
            # 获取 end_link 到 base_link 的变换
            trans = self.tf_buffer.lookup_transform('base_link', 'link6', rclpy.time.Time())
            t_end2base = np.array([trans.transform.translation.x,
                                   trans.transform.translation.y,
                                   trans.transform.translation.z])
            q_end2base = np.array([trans.transform.rotation.x,
                                   trans.transform.rotation.y,
                                   trans.transform.rotation.z,
                                   trans.transform.rotation.w])

            # 构造 T_end2base
            T_end2base = tf_transformations.quaternion_matrix(q_end2base)
            T_end2base[:3, 3] = t_end2base

            # 转换到 base_link
            p_base = T_end2base @ p_end
            self.get_logger().info(f"[base_link]  x={p_base[0]:.3f}  "
                                   f"y={p_base[1]:.3f}  z={p_base[2]:.3f}")

        except (tf2_ros.LookupException, tf2_ros.ConnectivityException, tf2_ros.ExtrapolationException) as e:
            self.get_logger().error(f"Failed to get TF transform from end_link to base_link: {e}")
            return
        pose_msg = PoseStamped()
        pose_msg.header.stamp = self.get_clock().now().to_msg()
        pose_msg.header.frame_id = "base_link"
        pose_msg.pose.position.x = float(p_base[0])
        pose_msg.pose.position.y = float(p_base[1])
        pose_msg.pose.position.z = float(p_base[2])
        # 默认姿态：末端垂直向下，可换成实际抓取姿态
            # 2. 姿态：角度 → 弧度，再转四元数
        rx = np.radians(79)
        ry = np.radians(2.2)
        rz = np.radians(83)

        quat = R.from_euler('xyz', [rx, ry, rz]).as_quat()  # [qx, qy, qz, qw]
        pose_msg.pose.orientation.x = quat[0]
        pose_msg.pose.orientation.y = quat[1]
        pose_msg.pose.orientation.z = quat[2]
        pose_msg.pose.orientation.w = quat[3]
        # pose_msg.pose.orientation.x = 0.0
        # pose_msg.pose.orientation.y = 0.0
        # pose_msg.pose.orientation.z = 0.0
        # pose_msg.pose.orientation.w = 1.0
        self.target_pub.publish(pose_msg)

def main():
    rclpy.init()
    node = DebugRedBall()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    cv2.destroyAllWindows()
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()