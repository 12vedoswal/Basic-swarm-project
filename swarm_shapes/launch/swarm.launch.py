from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    return LaunchDescription([

        Node(
            package='swarm_dashboard',
            executable='dashboard',
            name='swarm_dashboard',
            output='screen'
        ),

        Node(
            package='swarm_shapes',
            executable='circle',
            name='circle_bot',
            output='screen'
        ),

        Node(
            package='swarm_shapes',
            executable='square',
            name='square_bot',
            output='screen'
        ),

        Node(
            package='swarm_shapes',
            executable='pentagon',
            name='pentagon_bot',
            output='screen'
        ),

        Node(
            package='swarm_shapes',
            executable='hexagon',
            name='hexagon_bot',
            output='screen'
        ),

    ])