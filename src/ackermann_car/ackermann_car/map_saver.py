"""
map_saver.py
在边建图边导航结束后，调用 slam_toolbox 的 service 保存地图。
 
用法：
    ros2 run slam_nav map_saver -- --map_name my_map --map_dir ~/maps
"""

import argparse
import os
 
import rclpy
from rclpy.node import Node
from slam_toolbox.srv import SaveMap
from nav2_msgs.srv import SaveMap as Nav2SaveMap
 
 
class MapSaverNode(Node):
 
    def __init__(self, map_path: str):
        super().__init__('map_saver_node')
        self.map_path = map_path
        self._done = False
 
        # 优先使用 slam_toolbox 自己的保存 service
        self.client = self.create_client(SaveMap, '/slam_toolbox/save_map')
 
        if not self.client.wait_for_service(timeout_sec=5.0):
            self.get_logger().warn(
                'slam_toolbox/save_map service 不可用，尝试 nav2_map_server...'
            )
            self._use_nav2_saver()
            return
 
        self._call_slam_toolbox_save()
 
    def _call_slam_toolbox_save(self):
        req = SaveMap.Request()
        req.name.data = self.map_path
 
        future = self.client.call_async(req)
        future.add_done_callback(self._save_callback)
 
    def _save_callback(self, future):
        try:
            resp = future.result()
            if resp.result:
                self.get_logger().info(f'地图已保存到: {self.map_path}.*')
            else:
                self.get_logger().error('slam_toolbox 保存地图失败')
        except Exception as e:
            self.get_logger().error(f'保存地图异常: {e}')
        finally:
            self._done = True
 
    def _use_nav2_saver(self):
        """回退方案：用命令行调用 map_saver_cli"""
        cmd = f'ros2 run nav2_map_server map_saver_cli -f {self.map_path}'
        self.get_logger().info(f'执行: {cmd}')
        ret = os.system(cmd)
        if ret == 0:
            self.get_logger().info(f'地图已保存到: {self.map_path}.*')
        else:
            self.get_logger().error('map_saver_cli 保存失败')
        self._done = True
 
    def is_done(self) -> bool:
        return self._done
 
 
def main():
    parser = argparse.ArgumentParser(description='保存 slam_toolbox 建图结果')
    parser.add_argument('--map_name', type=str, default='slam_map',
                        help='地图文件名（不含扩展名）')
    parser.add_argument('--map_dir',  type=str, default=os.path.expanduser('~/maps'),
                        help='保存目录')
    args, _ = parser.parse_known_args()
 
    os.makedirs(args.map_dir, exist_ok=True)
    map_path = os.path.join(args.map_dir, args.map_name)
 
    rclpy.init()
    node = MapSaverNode(map_path)
 
    import time
    timeout = 10.0
    start = time.time()
    while not node.is_done():
        rclpy.spin_once(node, timeout_sec=0.1)
        if time.time() - start > timeout:
            node.get_logger().error('保存超时')
            break
 
    node.destroy_node()
    rclpy.shutdown()
 
 
if __name__ == '__main__':
    main()