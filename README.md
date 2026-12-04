## How to Run

Build the package:

    cd ~/ros2_ws
    colcon build --packages-select number_counter
    source install/setup.bash

Run the number publisher:

    ros2 run number_counter number_publisher

Run the number counter:

    ros2 run number_counter number_counter
