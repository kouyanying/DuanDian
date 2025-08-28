#!/usr/bin/env python3
import time
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CameraInfo
from cv_bridge import CvBridge
import message_filters
import numpy as np
import tf_transformations
import tf2_ros
from geometry_msgs.msg import TransformStamped, PoseStamped
from scipy.spatial.transform import Rotation as R

# -------------------------------------------------------------
import os
import base64
import io
import cv2
from PIL import Image as PILImage
from openai import OpenAI

client = OpenAI(
    base_url="https://ark.cn-beijing.volces.com/api/v3",
    api_key="9ce78cb0-3e2d-4f50-964d-920c7a53fdb9"
)
MODEL_ID = "doubao-seed-1-6-250615"
PROMPT = "帮我框选门把手，以<bbox>x1 y1 x2 y2</bbox>的形式表示"
# -------------------------------------------------------------

class DebugDoorHandle(Node):
    def __init__(self):
        super().__init__('debug_door_handle')

        rgb_sub = message_filters.Subscriber(
            self, Image, '/ascamera_hp60c/camera_publisher/rgb0/image')
        depth_sub = message_filters.Subscriber(
            self, Image, '/ascamera_hp60c/camera_publisher/depth0/image_raw')
        info_sub = message_filters.Subscriber(
            self, CameraInfo, '/ascamera_hp60c/camera_publisher/rgb0/camera_info')

        self.target_pub = self.create_publisher(PoseStamped, '/door_handle_pose', 10)

        ts = message_filters.ApproximateTimeSynchronizer(
            [rgb_sub, depth_sub, info_sub], queue_size=10, slop=0.05)
        ts.registerCallback(self.cb)

        self.bridge = CvBridge()
        self.cnt = 0

        self.tf_buffer = tf2_ros.Buffer()
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer, self)
        self.get_logger().info("Node started, waiting for synchronized RGB+Depth+Info...")
        self.imgPath = None

    # ---------------------- 视觉定位函数 --------------------------
    def grounding_bbox(self, cv_img):
        """输入 OpenCV BGR 图像，返回 (x_min, y_min, x_max, y_max) 像素坐标"""
        img_rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
        pil_img = PILImage.fromarray(img_rgb)

        buffer = io.BytesIO()
        pil_img.save(buffer, format="JPEG")
        base64_img = base64.b64encode(buffer.getvalue()).decode()

        # 保存 Base64 编码的图片，用于调试
        try:
            timestamp = int(time.time())
            self.imgPath = f"/home/kyy/debug_image_{timestamp}.jpg"
            with open(self.imgPath, "wb") as f:
                f.write(base64.b64decode(base64_img))
            self.get_logger().info(f"Debug image saved successfully: {self.imgPath}")
        except Exception as e:
            self.get_logger().error(f"Failed to save debug image: {e}")

        response = client.chat.completions.create(
            model=MODEL_ID,
            messages=[{
                "role": "user",
                "content": [
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_img}"}},
                    {"type": "text", "text": PROMPT}
                ]
            }]
        )

        self.get_logger().info(f"Model response: {response}")

        bbox_content = response.choices[0].message.content
        self.get_logger().info(f"Grounding result: {bbox_content}")

        try:
            coords = list(map(float, bbox_content.strip("<bbox>").strip("</bbox>").split()))
            if len(coords) != 4:
                raise ValueError("bbox len != 4")
            h, w = cv_img.shape[:2]
            # 归一化坐标 → 像素坐标
            if max(coords) <= 1.0:
                x1, y1, x2, y2 = [int(c * side) for c, side in zip(coords, [w, h, w, h])]
            else:  # 已是像素
                x1, y1, x2, y2 = map(int, coords)
            # 保证顺序
            x1, x2 = sorted([x1, x2])
            y1, y2 = sorted([y1, y2])
            return x1, y1, x2, y2
        except Exception as e:
            self.get_logger().warn(f"Parse bbox error: {e}")
            return None
    # --------------------------------------------------------------

    def cb(self, rgb_msg, depth_msg, info_msg):
        self.cnt += 1
        self.get_logger().info(f"Synced frame #{self.cnt}")

        # 从保存的图片路径加载图片
        saved_image_path = self.imgPath  # 替换为您的保存图片路径
        if not os.path.exists(saved_image_path):
            self.get_logger().error(f"Saved image not found: {saved_image_path}")
            return

        cv_img = cv2.imread(saved_image_path)
        if cv_img is None:
            self.get_logger().error(f"Failed to load saved image: {saved_image_path}")
            return

        bbox = self.grounding_bbox(cv_img)
        if bbox is None:
            return
        x1, y1, x2, y2 = bbox

        # 中心像素，带越界保护
        u = np.clip((x1 + x2) // 2, 0, cv_img.shape[1] - 1)
        v = np.clip((y1 + y2) // 2, 0, cv_img.shape[0] - 1)

        # 模拟深度值（假设为1米）
        z = 1.0
        if np.isnan(z) or z <= 0:
            self.get_logger().info("Depth invalid.")
            return

        K = np.array(info_msg.k).reshape(3, 3)
        x = (u - K[0, 2]) * z / K[0, 0]
        y = (v - K[1, 2]) * z / K[1, 1]

        self.get_logger().info(f"[camera]  x={x:.3f}  y={y:.3f}  z={z:.3f}")

        # ------------ 手眼外参（相机 → end_link） ------------
        t = np.array([-0.07195341675102315,
                      0.025817036108230516,
                      0.03369722080740524])
        q = np.array([-0.132084952642717,
                      0.12499996987395434,
                      -0.6703003877451323,
                      0.7194622735109929])

        T_cam2end = tf_transformations.quaternion_matrix(q)
        T_cam2end[:3, 3] = t
        p_cam = np.array([x, y, z, 1.0])
        p_end = T_cam2end @ p_cam

        try:
            trans = self.tf_buffer.lookup_transform('base_link', 'link6', rclpy.time.Time())
            t_end2base = np.array([trans.transform.translation.x,
                                   trans.transform.translation.y,
                                   trans.transform.translation.z])
            q_end2base = np.array([trans.transform.rotation.x,
                                   trans.transform.rotation.y,
                                   trans.transform.rotation.z,
                                   trans.transform.rotation.w])
            T_end2base = tf_transformations.quaternion_matrix(q_end2base)
            T_end2base[:3, 3] = t_end2base
            p_base = T_end2base @ p_end
            self.get_logger().info(f"[base_link] x={p_base[0]:.3f}  y={p_base[1]:.3f}  z={p_base[2]:.3f}")
        except Exception as e:
            self.get_logger().error(f"TF error: {e}")
            return

        pose_msg = PoseStamped()
        pose_msg.header.stamp = self.get_clock().now().to_msg()
        pose_msg.header.frame_id = "base_link"
        pose_msg.pose.position.x = float(p_base[0])
        pose_msg.pose.position.y = float(p_base[1])
        pose_msg.pose.position.z = float(p_base[2])
        rx, ry, rz = np.radians([100, 6.321, 86.027])
        quat = R.from_euler('xyz', [rx, ry, rz]).as_quat()
        pose_msg.pose.orientation.x, pose_msg.pose.orientation.y, \
            pose_msg.pose.orientation.z, pose_msg.pose.orientation.w = quat
        self.target_pub.publish(pose_msg)

        # 可视化
        cv2.rectangle(cv_img, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.imshow("door_handle", cv_img)
        cv2.waitKey(1)

        # 保存框选后的图片
        try:
            timestamp = int(time.time())
            cv2.imwrite(f"/home/kyy/door_handle_{timestamp}.jpg", cv_img)
            self.get_logger().info(f"Saved door handle image: door_handle_{timestamp}.jpg")
        except Exception as e:
            self.get_logger().error(f"Failed to save door handle image: {e}")

def main():
    rclpy.init()
    node = DebugDoorHandle()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    cv2.destroyAllWindows()
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()