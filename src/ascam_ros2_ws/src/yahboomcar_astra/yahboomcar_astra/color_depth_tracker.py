import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2 as cv
import numpy as np

class RGBDepthViewer(Node):
    def __init__(self):
        super().__init__('rgb_depth_viewer')
        self.bridge = CvBridge()

        # 图像数据
        self.rgb_image = None
        self.depth_image = None

        # 鼠标事件相关
        self.select_rect = (0, 0, 0, 0)
        self.select_flag = False
        self.origin = (0, 0)

        # 创建订阅者
        self.rgb_sub = self.create_subscription(
            Image, '/ascamera_hp60c/camera_publisher/rgb0/image', self.rgb_callback, 10)
        self.depth_sub = self.create_subscription(
            Image, '/ascamera_hp60c/camera_publisher/depth0/image_raw', self.depth_callback, 10)

        # 窗口设置
        cv.namedWindow("RGB Image", cv.WINDOW_AUTOSIZE)
        cv.setMouseCallback("RGB Image", self.on_mouse)

    def rgb_callback(self, msg):
        try:
            self.rgb_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        except Exception as e:
            self.get_logger().error(f"RGB Image conversion error: {e}")

    def depth_callback(self, msg):
        try:
            encoding = msg.encoding
            if encoding in ['16UC1', '32FC1']:
                self.depth_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding=encoding)
            else:
                self.get_logger().warn(f"Unsupported depth encoding: {encoding}")
        except Exception as e:
            self.get_logger().error(f"Depth Image conversion error: {e}")

    def on_mouse(self, event, x, y, flags, param):
        if event == cv.EVENT_LBUTTONDOWN:
            self.select_flag = True
            self.origin = (x, y)
            self.select_rect = (x, y, 0, 0)
        elif event == cv.EVENT_MOUSEMOVE and self.select_flag:
            self.select_rect = (
                min(self.origin[0], x),
                min(self.origin[1], y),
                abs(x - self.origin[0]),
                abs(y - self.origin[1])
            )
        elif event == cv.EVENT_LBUTTONUP:
            self.select_flag = False
            self.select_rect = (
                min(self.origin[0], x),
                min(self.origin[1], y),
                abs(x - self.origin[0]),
                abs(y - self.origin[1])
            )

    def run(self):
        while rclpy.ok():
            if self.rgb_image is not None:
                frame = self.rgb_image.copy()

                # 显示选中的矩形框
                if self.select_rect[2] > 0 and self.select_rect[3] > 0:
                    x, y, w, h = self.select_rect
                    cv.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

                     # 采样网格设置
                    sample_rows, sample_cols = 5, 5
                    dx = w // sample_cols
                    dy = h // sample_rows

                    rgb_samples = []
                    depth_samples = []
 
                    for row in range(sample_rows):
                        for col in range(sample_cols):
                            px = x + col * dx + dx // 2
                            py = y + row * dy + dy // 2

                            # 画采样点
                            cv.circle(frame, (px, py), 2, (255, 0, 0), -1)

                            # 获取RGB值
                            bgr = self.rgb_image[py, px]
                            rgb_samples.append(bgr[::-1])  # BGR -> RGB

                            # 获取深度值
                            if self.depth_image is not None and py < self.depth_image.shape[0] and px < self.depth_image.shape[1]:
                               depth = self.depth_image[py, px]
                               if 0 < depth < 80000:  # 有效深度范围
                                  depth_samples.append(depth)

                # 计算平均RGB和深度
                avg_rgb = np.mean(rgb_samples, axis=0).astype(int)
                avg_depth = np.mean(depth_samples) if depth_samples else None

                # 打印信息
                self.get_logger().info(f"ROI: {self.select_rect} | Avg RGB: {avg_rgb} | Avg Depth: {avg_depth} mm")

            cv.imshow("RGB Image", frame)

        if self.depth_image is not None:
            depth_display = np.clip(self.depth_image / 1000.0, 0, 1)  # 显示归一化到 0~1
            depth_display = (depth_display * 255).astype(np.uint8)
            depth_display = cv.applyColorMap(depth_display, cv.COLORMAP_JET)
            cv.imshow("Depth Image", depth_display)

        cv.waitKey(1)

    def destroy_node(self):
        cv.destroyAllWindows()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    viewer = RGBDepthViewer()
    try:
        viewer.run()
    except Exception as e:
        viewer.get_logger().error(f"Exception occurred: {e}")
    finally:
        viewer.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()