1.激活can接口
bash can_activate.sh can0 1000000
2.启动相机
ros2 launch ascamera hp60c.launch.py
3.控制真机
ros2 launch piper start_single_piper.launch.py gripper_val_mutiple:=2
4.启动demo文件，发布信息
ros2 launch piper_with_gripper_moveit demo.launch.py publish_robot_description:=true use_fake_hardware:=true
5.视觉检测，发布目标位姿
python3 test.py
5.piper运动
ros2 launch motion_planning_python_api motion_planning_python_api_tutorial.launch.py
