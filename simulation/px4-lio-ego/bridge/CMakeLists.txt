cmake_minimum_required(VERSION 3.16)
project(oa150_gz_bridge LANGUAGES CXX)

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(rosgraph_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(gz-transport13 REQUIRED)

add_executable(oa150_gz_bridge bridge.cpp)
target_compile_features(oa150_gz_bridge PRIVATE cxx_std_17)
ament_target_dependencies(oa150_gz_bridge rclcpp sensor_msgs rosgraph_msgs geometry_msgs)
target_link_libraries(oa150_gz_bridge gz-transport13::core)
