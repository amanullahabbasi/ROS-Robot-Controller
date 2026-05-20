#!/usr/bin/env python3
import rospy

if __name__ == "__main__":
    rospy.init_node("test_node")

    print("Python print: node started")
    rospy.loginfo("Hello from the test node")
    rospy.logwarn("This is a warning")
    rospy.logerr("This is an error")

    rospy.sleep(1.0)

    print("Python print: end of program")
    rospy.loginfo("End of Program")