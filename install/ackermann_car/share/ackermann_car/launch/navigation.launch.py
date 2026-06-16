import os
import sys
from launch import LaunchDescription
from launch.actions import (
    IncludeLaunchDescription,
    DeclareLaunchArgument,
    TimerAction,
    SetEnvironmentVariable,
    Shutdown,
)
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    pkg_dir = get_package_share_directory('ackermann_car')

    # ── 可配置的启动延迟（秒），可通过命令行覆盖 ─────────────
    # ignition.launch.py 内部需要大约 5~8 秒完成控制器加载
    ignition_delay_arg = DeclareLaunchArgument(
        'ignition_delay', default_value='6.0',
        description='Ignition 仿真启动后等待稳定时间（秒）'
    )
    nav2_delay_arg = DeclareLaunchArgument(
        'nav2_delay', default_value='9.0',
        description='Nav2 节点启动延迟（秒），应晚于 odom_publisher'
    )
    lifecycle_delay_arg = DeclareLaunchArgument(
        'lifecycle_delay', default_value='11.0',
        description='lifecycle_manager 启动延迟（秒）'
    )
    rviz_delay_arg = DeclareLaunchArgument(
        'rviz_delay', default_value='15.0',
        description='RViz 启动延迟（秒）'
    )

    ignition_delay = LaunchConfiguration('ignition_delay')
    nav2_delay = LaunchConfiguration('nav2_delay')
    lifecycle_delay = LaunchConfiguration('lifecycle_delay')
    rviz_delay = LaunchConfiguration('rviz_delay')

    # ── 地图文件路径参数 ──────────────────────────────────────
    map_arg = DeclareLaunchArgument(
        'map',
        default_value=os.path.expanduser(
            '~/Desktop/ackerman_ws/maps/apartment.yaml'
        ),
        description='地图文件路径（.yaml）',
    )
    map_file = LaunchConfiguration('map')

    nav2_params = os.path.join(pkg_dir, 'config', 'nav2_params.yaml')
    bt_xml = os.path.join(
        pkg_dir, 'behavior_trees', 'ackermann_navigate.xml'
    )

    return LaunchDescription([
        map_arg,
        ignition_delay_arg,
        nav2_delay_arg,
        lifecycle_delay_arg,
        rviz_delay_arg,

        # 使用仿真时间
        SetEnvironmentVariable("ROS_USE_SIM_TIME", "1"),

        # ── 1. 底座仿真（Gazebo + 控制器 + lidar bridge）────
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(pkg_dir, 'launch', 'ignition.launch.py')
            ),
        ),

        # ── 2. 里程计 + Nav2 桥接 ────────────────────────────
        # 在 ignition 启动后延迟 ignition_delay 秒，确保控制器管理器就绪
        TimerAction(period=ignition_delay, actions=[
            Node(
                package='ackermann_car',
                executable='odom_publisher',
                name='odom_publisher',
                parameters=[{
                    'wheelbase': 0.30,
                    'wheel_radius': 0.05,
                    'use_sim_time': True,
                }],
                output='screen',
            ),
        ]),

        TimerAction(period=ignition_delay, actions=[
            Node(
                package='ackermann_car',
                executable='nav2_ackermann_bridge',
                name='nav2_ackermann_bridge',
                parameters=[{
                    'wheelbase': 0.30,
                    'use_sim_time': True,
                }],
                output='screen',
                respawn=True,
                respawn_delay=2.0,
            ),
        ]),

        # ── 3. Nav2 节点 ──────────────────────────────────────
        TimerAction(period=nav2_delay, actions=[
            Node(
                package='nav2_map_server',
                executable='map_server',
                name='map_server',
                parameters=[
                    nav2_params,
                    {'yaml_filename': map_file, 'use_sim_time': True},
                ],
                output='screen',
            ),
            Node(
                package='nav2_amcl',
                executable='amcl',
                name='amcl',
                parameters=[nav2_params, {'use_sim_time': True}],
                output='screen',
            ),
            Node(
                package='nav2_controller',
                executable='controller_server',
                name='controller_server',
                parameters=[nav2_params, {'use_sim_time': True}],
                output='screen',
            ),
            Node(
                package='nav2_planner',
                executable='planner_server',
                name='planner_server',
                parameters=[nav2_params, {'use_sim_time': True}],
                output='screen',
            ),
            Node(
                package='nav2_behaviors',
                executable='behavior_server',
                name='behavior_server',
                parameters=[nav2_params, {'use_sim_time': True}],
                output='screen',
            ),
            Node(
                package='nav2_bt_navigator',
                executable='bt_navigator',
                name='bt_navigator',
                parameters=[
                    nav2_params,
                    {
                        'use_sim_time': True,
                        'default_nav_to_pose_bt_xml': bt_xml,
                        'default_nav_through_poses_bt_xml': bt_xml,
                    },
                ],
                output='screen',
            ),
            Node(
                package='nav2_waypoint_follower',
                executable='waypoint_follower',
                name='waypoint_follower',
                parameters=[nav2_params, {'use_sim_time': True}],
                output='screen',
            ),
            Node(
                package='nav2_smoother',
                executable='smoother_server',
                name='smoother_server',
                parameters=[nav2_params, {'use_sim_time': True}],
                output='screen',
            ),
        ]),

        # ── 4. Lifecycle 管理器 ──────────────────────────────
        TimerAction(period=lifecycle_delay, actions=[
            Node(
                package='nav2_lifecycle_manager',
                executable='lifecycle_manager',
                name='lifecycle_manager_localization',
                parameters=[{
                    'use_sim_time': True,
                    'autostart': True,
                    'node_names': ['map_server', 'amcl'],
                    'bond_timeout': 15.0,   # 适当延长超时，防止偶发延迟失败
                }],
                output='screen',
            ),
            Node(
                package='nav2_lifecycle_manager',
                executable='lifecycle_manager',
                name='lifecycle_manager_navigation',
                parameters=[{
                    'use_sim_time': True,
                    'autostart': True,
                    'node_names': [
                        'controller_server',
                        'planner_server',
                        'behavior_server',
                        'bt_navigator',
                        'waypoint_follower',
                        'smoother_server',
                    ],
                    'bond_timeout': 15.0,
                }],
                output='screen',
            ),
        ]),

        # ── 5. RViz ──────────────────────────────────────────
        TimerAction(period=rviz_delay, actions=[
            Node(
                package='rviz2',
                executable='rviz2',
                name='rviz2',
                arguments=[
                    '-d', os.path.join(pkg_dir, 'config', 'nav2.rviz'),
                ],
                parameters=[{'use_sim_time': True}],
                output='screen',
            ),
        ]),
    ])