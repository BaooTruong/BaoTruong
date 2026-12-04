import rclpy
from rclpy.node import Node

import numpy as np
import math

from sensor_msgs.msg import LaserScan
from ackermann_msgs.msg import AckermannDriveStamped


class OpponentController(Node):

    def __init__(self):
        super().__init__('opponent_controller')

        self.declare_parameter('scan_topic', '/opp_scan')
        self.declare_parameter('drive_topic', '/opp_drive')

        scan_topic = self.get_parameter('scan_topic').value
        drive_topic = self.get_parameter('drive_topic').value

        self.max_speed = 1.5
        self.max_steer = 0.4189

        self.prev_steer = 0.0
        self.prev_speed = 0.0

        self.scan_sub = self.create_subscription(
            LaserScan,
            scan_topic,
            self.scan_callback,
            10
        )

        self.drive_pub = self.create_publisher(
            AckermannDriveStamped,
            drive_topic,
            10
        )

        self.get_logger().info(
            f'Opponent controller started: {scan_topic} -> {drive_topic}'
        )

    def scan_callback(self, scan):

        ranges = np.array(scan.ranges, dtype=float)

        ranges[~np.isfinite(ranges)] = scan.range_max
        ranges = np.clip(ranges, 0.0, scan.range_max)

        angles = (
            scan.angle_min +
            np.arange(len(ranges)) * scan.angle_increment
        )

        front_mask = np.abs(angles) < 1.57

        front_ranges = ranges[front_mask]
        front_angles = angles[front_mask]

        if len(front_ranges) == 0:
            self.publish_drive(0.0, 0.0)
            return

        smooth = np.copy(front_ranges)

        for i in range(2, len(front_ranges) - 2):
            smooth[i] = np.mean(front_ranges[i-2:i+3])

        closest_index = int(np.argmin(smooth))
        closest_distance = smooth[closest_index]

        bubble_radius = 0.40

        bubble_size = max(
            1,
            int(bubble_radius / max(
                closest_distance * abs(scan.angle_increment), 0.001
            ))
        )

        start = max(0, closest_index - bubble_size)
        end = min(len(smooth), closest_index + bubble_size + 1)

        smooth[start:end] = 0.0

        free = smooth > 1.2

        best_start = None
        best_end = None
        current_start = None
        best_length = 0

        for i, value in enumerate(free):

            if value and current_start is None:
                current_start = i

            elif not value and current_start is not None:
                length = i - current_start

                if length > best_length:
                    best_length = length
                    best_start = current_start
                    best_end = i - 1

                current_start = None

        if current_start is not None:
            length = len(free) - current_start

            if length > best_length:
                best_start = current_start
                best_end = len(free) - 1

        if best_start is None:
            target_angle = 0.0
        else:
            target_index = (best_start + best_end) // 2
            target_angle = front_angles[target_index]

        target_steer = np.clip(
            target_angle,
            -self.max_steer,
            self.max_steer
        )

        steer = 0.80 * self.prev_steer + 0.20 * target_steer

        steer = np.clip(
            steer,
            self.prev_steer - 0.035,
            self.prev_steer + 0.035
        )

        self.prev_steer = float(steer)

        center_mask = np.abs(front_angles) < 0.25

        if np.any(center_mask):
            front_distance = float(np.min(front_ranges[center_mask]))
        else:
            front_distance = float(np.min(front_ranges))

        target_speed = self.max_speed * np.clip(
            front_distance / 3.0,
            0.0,
            1.0
        )

        if front_distance < 0.65:
            target_speed = 0.0

        speed = 0.75 * self.prev_speed + 0.25 * target_speed
        self.prev_speed = float(speed)

        self.publish_drive(speed, steer)

    def publish_drive(self, speed, steering):

        msg = AckermannDriveStamped()

        msg.drive.speed = float(speed)
        msg.drive.steering_angle = float(steering)

        self.drive_pub.publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = OpponentController()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
