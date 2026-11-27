#!/usr/bin/env python3
"""RectangleArea servisini sunan ROS2 düğümü.

width ve height alır, area = width * height döndürür.
Bonus: negatif değerleri reddeder (success=False).
"""

import rclpy
from rclpy.node import Node

from alan_interfaces.srv import RectangleArea


class RectangleAreaServer(Node):
    def __init__(self):
        super().__init__('rectangle_area_server')
        self.srv = self.create_service(
            RectangleArea,
            'rectangle_area',
            self.handle_request,
        )
        self.get_logger().info('RectangleArea servisi hazir -> /rectangle_area')

    def handle_request(self, request, response):
        width = request.width
        height = request.height

        # Bonus: negatif kenar geometrik olarak gecersiz -> reddet
        if width < 0.0 or height < 0.0:
            response.area = 0.0
            response.success = False
            response.message = (
                f'Negatif deger kabul edilmez (width={width}, height={height})'
            )
            self.get_logger().warn(response.message)
            return response

        response.area = width * height
        response.success = True
        response.message = f'{width} x {height} = {response.area}'
        self.get_logger().info(f'Istek: {width} x {height} -> {response.area}')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = RectangleAreaServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
