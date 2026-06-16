import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/yu/Desktop/workspace/ackerman_ws/install/ackermann_car'
