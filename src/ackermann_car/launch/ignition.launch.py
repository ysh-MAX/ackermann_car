import os
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.actions import SetEnvironmentVariable
import xacro

def generate_launch_description():
    pkg_dir = get_package_share_directory('ackermann_car')
    ign_pkg_dir = get_package_share_directory('ros_gz_sim')

    xacro_file = os.path.join(pkg_dir, 'urdf', 'ackermann_car.urdf.xacro')
    robot_description = xacro.process_file(xacro_file).toxml()

    world_file = os.path.join(pkg_dir, 'worlds', 'apartment.sdf')

    return LaunchDescription([
        SetEnvironmentVariable("ROS_USE_SIM_TIME", "1"),
        # ── 1. 启动 Ignition Gazebo ────────────────────────
        #    ⚡ 不再是 gazebo_ros/launch/gazebo.launch.py
        #    改为 ros_gz_sim/launch/ign_gazebo.launch.py
        #    launch_arguments 参数名由 'world' 改为 'ign_args'
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(ign_pkg_dir, 'launch', 'gz_sim.launch.py')
            ),
            launch_arguments={
                'gz_args': f'-r {world_file}',
            }.items(),
        ),

        # ── 2. robot_state_publisher
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{
                'robot_description': robot_description,
                'use_sim_time': True,
            }],
            # output="screen",
        ),

        # ── 3. 在 Ignition 中生成机器人模型 ──────────────
        #    ⚡ 不再是 gazebo_ros/spawn_entity.py
        #    改为 ros_gz_sim 的 create 节点
        Node(
            package='ros_gz_sim',
            executable='create',
            arguments=[
                '-name', 'ackermann_car',
                '-topic', 'robot_description',
                '-x', '0', '-y', '0', '-z', '0.1',
            ],
            # output="screen",
            parameters=[
                {'use_sim_time': True},
            ],
        ),

        # ── 4. 加载控制器（延迟等 Ignition 初始化） ───────
        TimerAction(period=3.0, actions=[
            Node(
                package='controller_manager',
                executable='spawner',
                arguments=['joint_state_broadcaster', '--controller-manager', '/controller_manager'],
                parameters=[
                {'use_sim_time': True},
            ],
            ),
        ]),

        TimerAction(period=4.0, actions=[
            Node(
                package='controller_manager',
                executable='spawner',
                arguments=['front_steer_controller',
                           '--controller-manager', '/controller_manager'],
                parameters=[
                {'use_sim_time': True},
            ],
            ),

            Node(
                package='controller_manager',
                executable='spawner',
                arguments=['wheel_velocity_controller',
                           '--controller-manager', '/controller_manager'],
                parameters=[
                {'use_sim_time': True},
            ],
            ),
        ]),

        # ── 5. Ackermann 控制器节点 ────────────────────────
        TimerAction(period=5.0, actions=[
            Node(
                package='ackermann_car',
                executable='ackermann_controller',
                name='ackermann_controller',
                parameters=[{
                    'wheelbase': 0.30,
                    'track_width': 0.28,
                    'wheel_radius': 0.05,
                    'max_steer': 0.7,
                    'use_sim_time': True,
                }],
                # output='screen',
            )
        ]),

        # ── 6. ros_gz_bridge Ignition ↔ ROS2 话题 ──
        #    ⚡ 这是 Ignition 特有的步骤,Gazebo Classic 不需要
        #
        #    格式：/ignition话题@ROS消息类型[ignition消息类型
        #      [ = Ignition → ROS（单向）
        #      ] = ROS → Ignition（单向）
        #      @ = 双向桥接
        #
        #    这里桥接激光雷达话题：
        #      Ignition 内部话题：/lidar
        #      ROS2 话题：/scan
        TimerAction(period=2.0, actions=[
            Node(
                package='ros_gz_bridge',
                executable='parameter_bridge',
                name='lidar_bridge',
                arguments=[
                    # 激光雷达： Ignition -> ROS2
                    '/lidar@sensor_msgs/msg/LaserScan[ignition.msgs.LaserScan',
                    # 时钟同步（仿真时间）
                    '/clock@rosgraph_msgs/msg/Clock[ignition.msgs.Clock',
                ],
                parameters=[
                    {
                        "override_frame_id": "lidar_link",
                        'use_sim_time': True,
                    }
                ],
                remappings=[
                    ('/lidar', '/scan'),
                ],
                # output='screen',
            ),
        ]),
    ])