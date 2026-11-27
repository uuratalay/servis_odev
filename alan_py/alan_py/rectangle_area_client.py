#!/usr/bin/env python3
"""RectangleArea servisini komut satirindan cagiran istemci.

Kullanim:
    ros2 run alan_py client <width> <height>
"""

import sys

import rclpy
from rclpy.node import Node

from alan_interfaces.srv import RectangleArea


class RectangleAreaClient(Node):
    def __init__(self):
        super().__init__('rectangle_area_client')
        self.cli = self.create_client(RectangleArea, 'rectangle_area')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Servis bekleniyor...')
        self.req = RectangleArea.Request()

    def send_request(self, width, height):
        self.req.width = width
        self.req.height = height
        future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, future)
        return future.result()


def main(args=None):
    rclpy.init(args=args)

    # Komut satirindan iki sayi bekleniyor
    if len(sys.argv) != 3:
        print('Kullanim: ros2 run alan_py client <width> <height>')
        rclpy.shutdown()
        return

    try:
        width = float(sys.argv[1])
        height = float(sys.argv[2])
    except ValueError:
        print('Hata: width ve height sayisal olmali.')
        rclpy.shutdown()
        return

    client = RectangleAreaClient()
    response = client.send_request(width, height)

    if response.success:
        client.get_logger().info(
            f'Sonuc: {width} x {height} = {response.area}'
        )
    else:
        client.get_logger().error(f'Basarisiz: {response.message}')

    client.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
