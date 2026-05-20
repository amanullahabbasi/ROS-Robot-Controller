# ROS Robot Controller

A small ROS Noetic practice workspace for learning Python nodes, Catkin packages,
and basic ROS command-line workflows.

## Contents

- `src/my_robot_controller`: Catkin package for practice controller nodes.
- `scripts/my_first_node.py`: A simple `rospy` node that prints and logs messages.

## Run It

In Ubuntu/WSL, from a ROS Noetic environment:

```bash
cd ~/catkin_ws
catkin_make
source devel/setup.bash
roscore
```

Open a second terminal, source the workspace again, then run the node:

```bash
cd ~/catkin_ws
source devel/setup.bash
rosrun my_robot_controller my_first_node.py
```

If you edit files on Windows and see a `python3\r` error, convert the script back
to Linux line endings:

```bash
sed -i 's/\r$//' src/my_robot_controller/scripts/my_first_node.py
chmod +x src/my_robot_controller/scripts/my_first_node.py
```

## Notes

This repo is meant as a beginner-friendly ROS 1 practice project before applying
the same ideas to the Dingobot simulation workspace.
