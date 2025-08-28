cmake_minimum_required(VERSION 3.22)
project(motion_planning_python_api)

find_package(ament_cmake REQUIRED)

ament_package()


install(PROGRAMS
  scripts/motion_planning_python_api_tutorial.py
  scripts/circle.py
  scripts/di.py
  scripts/motion_planning_python_api_planning_scene.py
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY config launch
	DESTINATION share/${PROJECT_NAME}
	)
