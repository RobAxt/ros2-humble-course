from pathlib import Path
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    modelo = Path(__file__).with_name('modelo.urdf').read_text()
    return LaunchDescription([
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': modelo}]),
        Node(package='rviz2', executable='rviz2')
    ])
