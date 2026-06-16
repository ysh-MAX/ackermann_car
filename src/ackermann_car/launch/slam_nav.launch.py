import os
from launch import LaunchDescription
from launch.actions import (
    IncludeLaunchDescription, 
    TimerAction, 
    DeclareLaunchArgument,
    GroupAction,
    LogInfo,
    )
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from ament_index_python.packages import get_package_share_directory
from launch_ros.actions import Node, SetParameter
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    pkg_dir = get_package_share_directory('ackermann_car')

    # launch 参数
    declare_use_sim_time = DeclareLaunchArgument('use_sim_time', default_value='true', description="使用仿真时间")
    declare_use_rviz = DeclareLaunchArgument('use_rviz', default_value='true', description='是否启动 rviz')

    use_sim_time = LaunchConfiguration('use_sim_time')
    use_rviz = LaunchConfiguration('use_rviz')

    # 配置文件路径
    slam_config = os.path.join(pkg_dir, 'config', 'slam_toolbox_online.yaml')
    nav2_config = os.path.join(pkg_dir, 'config', 'nav2_slam_params.yaml')
    rviz_config = os.path.join(pkg_dir, 'config', 'slam_nav2.rviz')

    # 全局 use_sim_time 设置（所有节点继承）
    set_sim_time = SetParameter(name='use_sim_time', value=use_sim_time)

    bt_xml = os.path.join(
        pkg_dir, 'behavior_trees', 'ackermann_navigate.xml'
    )

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_dir, 'launch', 'ignition.launch.py')
        )
    )
    
    odom_publisher = TimerAction(period=6.0, actions=[
        Node(
            package='ackermann_car',
            executable='odom_publisher',
            name='odom_publisher',
            parameters=[{'use_sim_time': True}],
            output='screen',
        ),
    ])

    twist_to_ack = Node(
        package='ackermann_car',
        executable='twist_to_ackermann',
        parameters=[{'use_sim_time': use_sim_time, 'wheel_base': 0.30}]
    )

    # 1. slam_toolbox 在线建图节点
    #    - 发布 /map 话题（OccupancyGrid）
    #    - 发布 map -> odom TF
    #    - 不需要初始位姿，启动即开始建图
    slam_toolbox_node = TimerAction(period=6.5, actions=[
        Node(
            package='slam_toolbox',
            executable='async_slam_toolbox_node',
            name='slam_toolbox',
            output='screen',
            parameters=[
                slam_config,
                {'use_sim_time': use_sim_time}
            ],
            remappings=[
                ('/scan', '/scan')
            ],
        ),
    ])

    # 2.Nav2 各节点
    # 延迟 3 秒启动，等 slam_toolbox 先发布第一帧 /map 和 TF
    # 2-1 controller_server
    controller_server = Node(
        package='nav2_controller',
        executable='controller_server',
        name='controller_server',
        output='screen',
        parameters=[
            nav2_config,
            {'use_sim_time': use_sim_time}
        ],
        remappings=[('/cmd_vel', '/cmd_vel')]
    )

    # 2-2 planner_server
    planner_server = Node(
        package='nav2_planner',
        executable='planner_server',
        name='planner_server',
        output='screen',
        parameters=[nav2_config, {'use_sim_time': use_sim_time}]
    )

    # 2-3 recoveries_server（behavior_server）
    recoveries_server = Node(
        package='nav2_behaviors',
        executable='behavior_server',
        name='behavior_server',
        output='screen',
        parameters=[nav2_config, {'use_sim_time': use_sim_time}]
    )

    # 2-4 bt_navigator
    bt_navigator = Node(
        package='nav2_bt_navigator',
        executable='bt_navigator',
        name='bt_navigator',
        output='screen',
        parameters=[
            nav2_config, 
            {
                'use_sim_time': use_sim_time,
                'default_nav_to_pose_bt_xml': bt_xml,
                'default_nav_through_poses_bt_xml': bt_xml,
            },
            ]
    )

    # 2-5 nav2_lifecycle_manager — 统一管理 Nav2 节点生命周期
    #     注意：slam_toolbox 不在此列表中（它自己管理自己的生命周期）
    lifecycle_manager_nav2 = Node(
        package='nav2_lifecycle_manager',
        executable='lifecycle_manager',
        name='lifecycle_manager_nav2',
        output='screen',
        parameters=[{
            'use_sim_time': use_sim_time,
            'autostart': True,
            'node_names': [
                'controller_server',
                'planner_server',
                'behavior_server',
                'bt_navigator',
            ]
        }],
    )

    # 将 Nav2 节点延迟 3 秒启动
    nav2_group = TimerAction(
        period=9.0,
        actions=[
            LogInfo(msg='[slam_nav] slam_toolbox 已就绪，开始启动 Nav2...'),
            controller_server,
            planner_server,
            recoveries_server,
            bt_navigator,
            lifecycle_manager_nav2,
        ]
    )

    # 3. RViz2
    rviz_node = TimerAction(period=12.0, actions=[
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            arguments=['-d', rviz_config],
            parameters=[{'use_sim_time': use_sim_time}],
            condition=IfCondition(use_rviz)
        )
    ])

    return LaunchDescription([
        declare_use_sim_time,
        declare_use_rviz,
        set_sim_time,
        gazebo,
        odom_publisher,
        twist_to_ack,
        slam_toolbox_node,
        nav2_group,
        rviz_node,
    ])