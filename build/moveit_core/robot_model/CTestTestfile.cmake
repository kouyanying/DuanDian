# CMake generated Testfile for 
# Source directory: /home/kyy/ws_moveit/src/moveit2/moveit_core/robot_model
# Build directory: /home/kyy/ws_moveit/build/moveit_core/robot_model
# 
# This file includes the relevant testing commands required for 
# testing this directory and lists subdirectories to be tested as well.
add_test([=[test_robot_model]=] "/usr/bin/python3" "-u" "/opt/ros/humble/share/ament_cmake_test/cmake/run_test.py" "/home/kyy/ws_moveit/build/moveit_core/test_results/moveit_core/test_robot_model.gtest.xml" "--package-name" "moveit_core" "--output-file" "/home/kyy/ws_moveit/build/moveit_core/ament_cmake_gtest/test_robot_model.txt" "--command" "/home/kyy/ws_moveit/build/moveit_core/robot_model/test_robot_model" "--gtest_output=xml:/home/kyy/ws_moveit/build/moveit_core/test_results/moveit_core/test_robot_model.gtest.xml")
set_tests_properties([=[test_robot_model]=] PROPERTIES  LABELS "gtest" REQUIRED_FILES "/home/kyy/ws_moveit/build/moveit_core/robot_model/test_robot_model" TIMEOUT "60" WORKING_DIRECTORY "/home/kyy/ws_moveit/build/moveit_core/robot_model" _BACKTRACE_TRIPLES "/opt/ros/humble/share/ament_cmake_test/cmake/ament_add_test.cmake;125;add_test;/opt/ros/humble/share/ament_cmake_gtest/cmake/ament_add_gtest_test.cmake;86;ament_add_test;/opt/ros/humble/share/ament_cmake_gtest/cmake/ament_add_gtest.cmake;93;ament_add_gtest_test;/home/kyy/ws_moveit/src/moveit2/moveit_core/robot_model/CMakeLists.txt;47;ament_add_gtest;/home/kyy/ws_moveit/src/moveit2/moveit_core/robot_model/CMakeLists.txt;0;")
