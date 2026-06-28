import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Dashboard(Node):
    
    def __init__(self):
        super().__init__('swarm_dashboard')
        self.subscriptions_ = self.create_subscription(String, '/swarm_status',self.status_callback,10)

        self.robot_status = {}

        self.timer_ = self.create_timer(2.0,self.display_dashboard)

        self.get_logger().info("Swarm Dashboard Started")

    def status_callback(self,msg):
        
        data = msg.data
        robot_name = data.split(":")[0]
        self.robot_status[robot_name] = data

    def display_dashboard(self):
        print("\n" + "=" * 75)
        print("     Swarm Robotics Dashboard    ")
        print("="*75)

        if len(self.robot_status) == 0:
            print('No Active Robots')

        else:
            for status in self.robot_status.items():
                print(status)
        print("="* 75)
        

def main(args=None):
    rclpy.init(args=args)
    node=Dashboard()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
