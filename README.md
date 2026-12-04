## How to Run

Build the package:

    cd ~/ros2_ws
    colcon build --packages-select number_counter
    source install/setup.bash

Run the number publisher (Terminal 1):

    ros2 run number_counter number_publisher

Run the number counter (Terminal 2):

    ros2 run number_counter number_counter

Monitor the topics (Terminal 3):

    ros2 topic echo /number

    ros2 topic echo /number_count
