import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/kyy/ws_moveit/src/ascam_ros2_ws/install/yahboomcar_mediapipe'
