import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import String
import time

class CircleDrawer(Node):
    def __init__(self):
        super().__init__('circle_drawer')
        self.publisher_ = self.create_publisher(Twist, '/turtle4/cmd_vel', 10)
        self.status_pub = self.create_publisher(String, '/swarm_status', 10)
        time.sleep(2)
        self.draw_circle()

    def move(self,linear,angular,duration):
        msg = Twist()
        msg.linear.x = linear
        msg.angular.z = angular
        start_time = time.time()

        while time.time() - start_time < duration:
            self.publisher_.publish(msg)
            time.sleep(0.1)
        msg.linear.x = 0.0
        msg.angular.z = 0.0
        self.publisher_.publish(msg)

    def draw_circle(self):
        # for i in range(6):
        status = String()
        status.data = 'Cricle : Started'
        self.status_pub.publish(status)
        self.move(linear=2.0,angular=1.0,duration=6.3)
            # self.move(linear=0.0,angular=math.pi/3,duration=1.0)
        status.data = ' Circle : 100% Completed'
        self.status_pub.publish(status)
        self.get_logger().info('Circle completed')
        
def main(args=None):
    rclpy.init(args=args)
    node=CircleDrawer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
