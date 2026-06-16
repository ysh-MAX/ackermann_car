import os 
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python import get_package_share_directory

def generate_launch_description():
    pkg_dir = get_package_share_directory('ackermann_car')

    return LaunchDescription([
        # ── 1. 启动完整仿真（复用已有 launch） ──────────────
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(pkg_dir, 'launch', 'ignition.launch.py')
            ),
        ),

         # ── 2. 里程计节点 ────────────────────────────────────
         TimerAction(period=6.0, actions=[
             Node(
                 package='ackermann_car',
                 executable='odom_publisher',
                 name='odom_publisher',
                 parameters=[{'use_sim_time': True}],
                 output='screen',
             ),
         ]),

         # ── 3. slam_toolbox 在线建图 ─────────────────────────
         TimerAction(period=7.0, actions=[
             Node(
                 package='slam_toolbox',
                 executable='async_slam_toolbox_node',
                 name='slam_toolbox',
                 parameters=[
                     os.path.join(pkg_dir, 'config', 'slam_toolbox.yaml'),
                     {'use_sim_time': True},
                 ],
                 output='screen',
             ),
         ]),

         # ── 4. RViz 可视化 ───────────────────────────────────
         TimerAction(period=8.0, actions=[
             Node(
                 package='rviz2',
                 executable='rviz2',
                 name='rviz2',
                 arguments=['-d',
                        os.path.join(pkg_dir, 'config', 'slam.rviz')],
                parameters=[{'use_sim_time': True}],
             ),
         ]),
    ])