import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DaireParamNode(Node):
    """Kaplumbagayi parametrelere gore dairesel yorungede hareket ettiren dugum."""

    def __init__(self):
        super().__init__('daire_param')

        # Parametre tanimlari
        self.declare_parameter('linear_hiz', 2.0)
        self.declare_parameter('angular_hiz', 1.0)
        self.declare_parameter('frekans', 10.0)

        self.linear_hiz = float(self.get_parameter('linear_hiz').value)
        self.angular_hiz = float(self.get_parameter('angular_hiz').value)
        frekans = float(self.get_parameter('frekans').value)

        # Goreceli topic adi: namespace altinda otomatik olarak /<ns>/turtle1/cmd_vel olur
        self.publisher_ = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.timer_ = self.create_timer(1.0 / frekans, self.yayinla)

        self.get_logger().info(
            f'daire_param baslatildi -> namespace={self.get_namespace()}, '
            f'linear_hiz={self.linear_hiz}, angular_hiz={self.angular_hiz}'
        )

    def yayinla(self):
        msg = Twist()
        msg.linear.x = self.linear_hiz
        msg.angular.z = self.angular_hiz
        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = DaireParamNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
