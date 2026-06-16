from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'ackermann_car'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*.xacro')),
        (os.path.join('share', package_name, 'config'), glob('config/*')),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share', package_name, 'worlds'), glob('worlds/*.sdf')),
        (os.path.join('share', package_name, 'behavior_trees'),
    glob('behavior_trees/*.xml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='yu',
    maintainer_email='yu@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'ackermann_controller = ackermann_car.ackermann_controller:main',
            'odom_publisher = ackermann_car.odom_publisher:main',
            'nav2_ackermann_bridge  = ackermann_car.nav2_ackermann_bridge:main',
            'nav_goal_sender = ackermann_car.nav_goal_sender:main',
            'map_saver       = ackermann_car.map_saver:main',
            'twist_to_ackermann = ackermann_car.twist_to_ackermann:main',
        ],
    },
)
