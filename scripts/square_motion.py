#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist

CMD_TOPIC = "/user/jetauto_controller/cmd_vel"

def move(pub, x, y, z, duration):
    msg = Twist()
    msg.linear.x = x
    msg.linear.y = y
    msg.angular.z = z

    rate = rospy.Rate(20)
    start = rospy.Time.now().to_sec()

    while not rospy.is_shutdown() and rospy.Time.now().to_sec() - start < duration:
        pub.publish(msg)
        rate.sleep()

    pub.publish(Twist())
    rospy.sleep(1)

def main():
    rospy.init_node("jetauto_square_motion")
    pub = rospy.Publisher(CMD_TOPIC, Twist, queue_size=10)

    rospy.sleep(2)

    for repeat in range(2):
        rospy.loginfo("Pattern %d started", repeat + 1)

        # 1. Move forward about 1 m
        move(pub, 0.20, 0.0, 0.0, 5.0)

        # 2. Move left about 1 m without changing heading
        move(pub, 0.0, 0.20, 0.0, 5.0)

        # 3. Rotate clockwise about 90 degrees
        move(pub, 0.0, 0.0, -0.50, 3.2)

        # 4. Move right about 1 m while facing inward
        move(pub, 0.0, -0.20, 0.0, 5.0)

        # 5. Return to start using advanced curved motion
        move(pub, 0.20, 0.0, 0.30, 8.0)

    rospy.loginfo("Pattern completed twice")
    pub.publish(Twist())

if __name__ == "__main__":
    main()