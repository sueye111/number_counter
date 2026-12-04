## How to Run

Build the package:

    cd ~/ros2_ws
    colcon build --packages-select my_cpp_pkg
    source install/setup.bash

Run the C++ node:

    ros2 run my_cpp_pkg cpp_node

Run the robot news station:

    ros2 run my_cpp_pkg robot_news_station

Run the smartphone node:

    ros2 run my_cpp_pkg smartphone
