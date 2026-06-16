"""
nav_goal_sender.py
通过 Nav2 SimpleCommander API 发送导航目标
 
用法：
    单点导航：
        ros2 run slam_nav nav_goal_sender -- --mode single --x 2.0 --y 1.0 --yaw 0.0
 
    多点巡逻（循环）：
        ros2 run slam_nav nav_goal_sender -- --mode patrol
 
    边建图边探索（手动指定若干探索点）：
        ros2 run slam_nav nav_goal_sender -- --mode explore
"""

import argparse
import math
import sys
import rclpy
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
from geometry_msgs.msg import PoseStamped
from rclpy.duration import Duration

# 工具函数
def make_pose(navigator: BasicNavigator,
              x: float, y: float, yaw: float) -> PoseStamped:
    """
    构造 map 坐标系下的 PoseStamped。
    stamp 使用 navigator 的当前时间（仿真时间同步）。
    frame_id 固定为 map，与 Nav2 planner 期望一致。
    """
    pose = PoseStamped()
    pose.header.frame_id = 'map'
    pose.header.stamp = navigator.get_clock().now().to_msg()

    pose.pose.position.x = x
    pose.pose.position.y = y
    pose.pose.position.z = 0.0

    # yaw -> 四元数（只有z/w分量）
    pose.pose.orientation.x = 0.0
    pose.pose.orientation.y = 0.0
    pose.pose.orientation.z = math.sin(yaw / 2.0)
    pose.pose.orientation.w = math.cos(yaw / 2.0)

    return pose

def wait_for_result(navigator: BasicNavigator, goal_desc: str) -> bool:
    """
    阻塞等待导航结果，期间打印进度反馈。
    返回 True 表示成功，False 表示失败/取消。
    """
    i = 0
    while not navigator.isTaskComplete():
        i += 1
        feedback = navigator.getFeedback()
        if feedback and i % 50 == 0:
            dist = feedback.distance_remaining
            print(f'  [{goal_desc}] 距目标还有 {dist:.2f} m ...')
        
        result = navigator.getResult()
        if result == TaskResult.SUCCEEDED:
            print(f'  [{goal_desc}] 导航成功')
            return True
        elif result == TaskResult.CANCELED:
            print(f'  [{goal_desc}] 导航被取消')
            return False
        else:
            print(f'  [{goal_desc}] 导航失败（result={result}）')
            return False
        
# 单点导航
def mode_single(navigator: BasicNavigator, x: float, y: float, yaw: float):
    print(f'\n[单点导航] 目标: x={x:.2f}  y={y:.2f}  yaw={math.degrees(yaw):.1f}°')

    goal = make_pose(navigator, x, y, yaw)
    navigator.goToPose(goal)
    wait_for_result(navigator, f'({x:.1f},{y:.1f})')

# 多点巡逻（按顺序访问，循环一次）
# 根据你的地图修改这些点
PATROL_WAYPOINTS = [
    (1.0,  0.0,  0.0),
    (1.0,  1.5,  1.5708),
    (0.0,  1.5,  3.1416),
    (0.0,  0.0, -1.5708),
]

def mode_patrol(navigator: BasicNavigator):
    print(f'\n[巡逻模式] 共 {len(PATROL_WAYPOINTS)} 个路点，执行一次巡逻...')
 
    waypoints = []
    for idx, (x, y, yaw) in enumerate(PATROL_WAYPOINTS):
        waypoints.append(make_pose(navigator, x, y, yaw))
        print(f'  路点 {idx+1}: x={x:.2f}  y={y:.2f}  yaw={math.degrees(yaw):.1f}°')
 
    navigator.followWaypoints(waypoints)
 
    i = 0
    while not navigator.isTaskComplete():
        i += 1
        feedback = navigator.getFeedback()
        if feedback and i % 40 == 0:
            current = feedback.current_waypoint + 1
            total   = len(PATROL_WAYPOINTS)
            print(f'  正在前往路点 {current}/{total} ...')
 
    result = navigator.getResult()
    if result == TaskResult.SUCCEEDED:
        print('[巡逻模式] 全部路点完成')
    else:
        print(f'[巡逻模式] 未完成，result={result}')

# 边建图边探索（按顺序前往若干未知区域目标点）
# 探索点：在地图未知区域附近设置目标，让 slam_toolbox 边走边建图
# allow_unknown=true 已在 planner 参数里打开，可以规划到未知区域边缘
EXPLORE_WAYPOINTS = [
    ( 2.0,  0.0,  0.0),
    ( 2.0,  2.0,  1.5708),
    ( 0.0,  2.0,  3.1416),
    (-2.0,  0.0, -1.5708),
    ( 0.0,  0.0,  0.0),    # 最后回原点
]

def mode_explore(navigator: BasicNavigator):
    print(f'\n[探索建图模式] 共 {len(EXPLORE_WAYPOINTS)} 个探索点')
    print('  slam_toolbox 将在行进过程中持续建图...\n')
 
    for idx, (x, y, yaw) in enumerate(EXPLORE_WAYPOINTS):
        desc = f'探索点 {idx+1}/{len(EXPLORE_WAYPOINTS)} ({x:.1f},{y:.1f})'
        print(f'[探索] 前往 {desc}')
 
        # 每次发送目标前重新获取当前时间戳，避免旧时间戳 TF 问题
        goal = make_pose(navigator, x, y, yaw)
        navigator.goToPose(goal)
        success = wait_for_result(navigator, desc)
 
        if not success:
            print(f'  [探索] 跳过此点，继续下一个探索点')
            continue
 
    print('\n[探索建图模式] 探索完成，可以保存地图：')
    print('  ros2 run nav2_map_server map_saver_cli -f ~/my_map')

def main():
    parser = argparse.ArgumentParser(description='Nav2 导航目标发送器')
    parser.add_argument('--mode',   type=str,   default='single',
                        choices=['single', 'patrol', 'explore'],
                        help='运行模式')
    parser.add_argument('--x',      type=float, default=1.0,  help='单点目标 x')
    parser.add_argument('--y',      type=float, default=0.0,  help='单点目标 y')
    parser.add_argument('--yaw',    type=float, default=0.0,  help='单点目标 yaw（弧度）')
    args, _ = parser.parse_known_args()
 
    rclpy.init()
    navigator = BasicNavigator()
 
    # 等待 Nav2 全部节点激活（lifecycle active 状态）
    print('[slam_nav] 等待 Nav2 激活...')
    navigator.waitUntilNav2Active(localizer='')
    # localizer='' 表示不等待 amcl/localizer，
    # 因为定位由 slam_toolbox 提供，不走 Nav2 的 localizer 生命周期
 
    print('[slam_nav] Nav2 已就绪，开始导航\n')
 
    try:
        if args.mode == 'single':
            mode_single(navigator, args.x, args.y, args.yaw)
        elif args.mode == 'patrol':
            mode_patrol(navigator)
        elif args.mode == 'explore':
            mode_explore(navigator)
    except KeyboardInterrupt:
        print('\n[slam_nav] 用户中断，取消当前任务')
        navigator.cancelTask()
    finally:
        navigator.lifecycleShutdown()
        rclpy.shutdown()
 
 
if __name__ == '__main__':
    main()