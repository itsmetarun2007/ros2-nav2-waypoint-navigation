#!/usr/bin/env python3
import rclpy
from nav2_simple_commander.robot_navigator import BasicNavigator
from geometry_msgs.msg import PoseStamped 
import tf_transformations

def create_pose_stamped(navigator: BasicNavigator, position_x, position_y, orientation_z, ):
    tq_x, tq_y, tq_z, tq_w = tf_transformations.quaternion_from_euler(0.0, 0.0, orientation_z)
    pose_stamped = PoseStamped()
    pose_stamped.header.frame_id = 'map'
    pose_stamped.header.stamp = navigator.get_clock().now().to_msg()
    pose_stamped.pose.position.x = position_x
    pose_stamped.pose.position.y = position_y
    pose_stamped.pose.position.z = 0.0
    pose_stamped.pose.orientation.x = tq_x
    pose_stamped.pose.orientation.y = tq_y
    pose_stamped.pose.orientation.z = tq_z
    pose_stamped.pose.orientation.w = tq_w
    return pose_stamped

def main(args=None):
    #---Init
    rclpy.init(args=args)
    nav= BasicNavigator()
  
    #--- set initial pose
    initial_pose=create_pose_stamped(nav, 0.0, 0.0, 0.0)

    #--- wait for navigation2
    nav.waitUntilNav2Active()

    #--- set nav2 goal pose
    goal_pose1=create_pose_stamped(nav, 3.5, 1.0, 1.57)
    goal_pose2=create_pose_stamped(nav, 2.0, 2.5, 3.14)
    goal_pose3=create_pose_stamped(nav, 0.5, 1.0, -1.57)
    goal_pose4=create_pose_stamped(nav, 0.0, 0.0, 0.0)

    # nav.goToPose(goal_pose1)

    # while not nav.isTaskComplete():
    #     feedback = nav.getFeedback()
    #     #print(feedback)

    waypoints = [goal_pose1, goal_pose2, goal_pose3, goal_pose4]
    nav.followWaypoints(waypoints)
    while not nav.isTaskComplete():
        feedback = nav.getFeedback()
        #print(feedback)

    print(nav.getResult())
    
    #--- shutdowwnS
    rclpy.shutdown()
if __name__ == '__main__':
    main()
