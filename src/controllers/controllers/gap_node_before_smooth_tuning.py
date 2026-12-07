import rclpy
from rclpy.node import Node

import numpy as np
import math
import time

from sensor_msgs.msg import LaserScan
from ackermann_msgs.msg import AckermannDriveStamped


class ReactiveFollowGap(Node):

    def __init__(self):
        super().__init__('reactive_node')

        # =====================================
        # VEHICLE SETTINGS
        # =====================================

        self.max_steer = 0.4189
        self.max_speed = 1.8

        # =====================================
        # LIDAR SETTINGS
        # =====================================

        self.front_angle = 1.35
        self.max_range = 5.0

        self.emergency_distance = 0.35
        self.safe_distance = 1.8

        # =====================================
        # GAP SETTINGS
        # =====================================

        self.free_threshold = 1.0
        self.min_gap_width = 12

        self.bubble_radius = 0.35

        # =====================================
        # STEERING SMOOTHING
        # =====================================

        self.steer_alpha = 0.08
        self.max_steer_change = 0.020

        self.target_alpha = 0.10

        # =====================================
        # SPEED SETTINGS
        # =====================================

        self.max_acceleration = 0.5
        self.max_deceleration = 2.0

        # =====================================
        # STATE
        # =====================================

        self.prev_target = 0.0
        self.smooth_target = 0.0

        self.last_steer = 0.0
        self.current_speed = 0.0

        self.last_time = time.time()
        self.last_log_time = time.time()

        # =====================================
        # ROS
        # =====================================

        self.lidar_sub = self.create_subscription(
            LaserScan,
            '/scan',
            self.lidar_callback,
            10
        )

        self.drive_pub = self.create_publisher(
            AckermannDriveStamped,
            '/drive',
            10
        )

        self.get_logger().info(
            'Stable Follow Gap Controller Started'
        )

    # =====================================
    # PREPROCESS LIDAR
    # =====================================

    def preprocess_lidar(self, ranges):

        ranges = np.array(ranges, dtype=np.float32)

        ranges = np.nan_to_num(
            ranges,
            nan=0.0,
            posinf=self.max_range,
            neginf=0.0
        )

        ranges = np.clip(
            ranges,
            0.0,
            self.max_range
        )

        # Smooth LiDAR data
        kernel = np.ones(5, dtype=np.float32) / 5.0

        return np.convolve(
            ranges,
            kernel,
            mode='same'
        )

    # =====================================
    # SAFETY BUBBLE
    # =====================================

    def apply_safety_bubble(
        self,
        ranges,
        angles,
        angle_increment
    ):

        processed = ranges.copy()

        if len(processed) == 0:
            return processed

        closest_index = int(np.argmin(processed))
        closest_distance = float(processed[closest_index])

        if closest_distance <= 0.0:
            return processed

        bubble_angle = math.atan2(
            self.bubble_radius,
            max(closest_distance, 0.1)
        )

        bubble_size = int(
            bubble_angle / max(abs(angle_increment), 1e-6)
        )

        start = max(0, closest_index - bubble_size)
        end = min(len(processed), closest_index + bubble_size + 1)

        processed[start:end] = 0.0

        return processed

    # =====================================
    # FIND GAPS
    # =====================================

    def find_gaps(self, ranges):

        free_space = ranges > self.free_threshold

        gaps = []
        start = None

        for i in range(len(free_space)):

            if free_space[i] and start is None:
                start = i

            elif not free_space[i] and start is not None:

                end = i - 1

                if end - start + 1 >= self.min_gap_width:
                    gaps.append((start, end))

                start = None

        if start is not None:

            end = len(free_space) - 1

            if end - start + 1 >= self.min_gap_width:
                gaps.append((start, end))

        return gaps

    # =====================================
    # SELECT STABLE GAP
    # =====================================

    def select_gap(self, gaps, ranges, angles):

        best_gap = None
        best_score = -float('inf')

        for start, end in gaps:

            gap_ranges = ranges[start:end + 1]
            gap_angles = angles[start:end + 1]

            if len(gap_ranges) == 0:
                continue

            center_angle = float(
                (gap_angles[0] + gap_angles[-1]) / 2.0
            )

            width = end - start + 1

            average_distance = float(
                np.mean(gap_ranges)
            )

            # Score: ưu tiên gap rộng, xa và gần hướng cũ
            continuity_penalty = abs(
                center_angle - self.prev_target
            )

            center_penalty = abs(center_angle)

            score = (
                0.025 * width
                + 0.8 * average_distance
                - 2.5 * continuity_penalty
                - 1.5 * center_penalty
            )

            if score > best_score:

                best_score = score
                best_gap = (start, end)

        return best_gap

    # =====================================
    # SELECT TARGET
    # =====================================

    def select_target(self, gap, ranges, angles):

        start, end = gap

        gap_ranges = ranges[start:end + 1]
        gap_angles = angles[start:end + 1]

        if len(gap_ranges) == 0:
            return 0.0, 0.0

        # Bỏ phần sát hai mép gap
        margin = int(len(gap_ranges) * 0.15)

        if len(gap_ranges) > 2 * margin + 2:

            gap_ranges = gap_ranges[margin:-margin]
            gap_angles = gap_angles[margin:-margin]

        # Tâm gap
        center_angle = float(
            (gap_angles[0] + gap_angles[-1]) / 2.0
        )

        # Tìm điểm xa nhất
        farthest_index = int(
            np.argmax(gap_ranges)
        )

        farthest_angle = float(
            gap_angles[farthest_index]
        )

        # Kết hợp tâm gap và điểm xa nhất
        target_angle = (
            0.75 * center_angle
            + 0.25 * farthest_angle
        )

        target_distance = float(
            gap_ranges[farthest_index]
        )

        return target_angle, target_distance

    # =====================================
    # SMOOTH TARGET
    # =====================================

    def smooth_target_angle(self, target):

        self.smooth_target = (
            (1.0 - self.target_alpha) * self.smooth_target
            + self.target_alpha * target
        )

        if abs(self.smooth_target) < 0.025:
            self.smooth_target = 0.0

        return self.smooth_target

    # =====================================
    # SMOOTH STEERING
    # =====================================

    def smooth_steering(self, target, dt):

        desired = (
            (1.0 - self.steer_alpha) * self.last_steer
            + self.steer_alpha * target
        )

        max_change = self.max_steer_change * (
            dt / 0.01
        )

        change = np.clip(
            desired - self.last_steer,
            -max_change,
            max_change
        )

        steering = self.last_steer + change

        steering = float(
            np.clip(
                steering,
                -self.max_steer,
                self.max_steer
            )
        )

        self.last_steer = steering

        return steering

    # =====================================
    # SPEED CONTROL
    # =====================================

    def calculate_speed(
        self,
        steering,
        front_distance,
        target_distance
    ):

        steering_factor = 1.0 - (
            abs(steering) / self.max_steer
        ) * 0.6

        steering_factor = np.clip(
            steering_factor,
            0.4,
            1.0
        )

        distance_factor = np.clip(
            (front_distance - self.emergency_distance)
            / (self.safe_distance - self.emergency_distance),
            0.0,
            1.0
        )

        target_factor = np.clip(
            target_distance / 2.0,
            0.4,
            1.0
        )

        speed = (
            self.max_speed
            * steering_factor
            * distance_factor
            * target_factor
        )

        if front_distance <= self.emergency_distance:
            speed = 0.0

        return float(
            np.clip(speed, 0.0, self.max_speed)
        )

    # =====================================
    # SMOOTH SPEED
    # =====================================

    def smooth_speed(self, desired_speed, dt):

        if desired_speed > self.current_speed:
            rate = self.max_acceleration
        else:
            rate = self.max_deceleration

        max_change = rate * dt

        change = np.clip(
            desired_speed - self.current_speed,
            -max_change,
            max_change
        )

        self.current_speed += change

        return float(
            np.clip(
                self.current_speed,
                0.0,
                self.max_speed
            )
        )

    # =====================================
    # PUBLISH
    # =====================================

    def publish_drive(self, steering, speed):

        msg = AckermannDriveStamped()

        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'base_link'

        msg.drive.steering_angle = float(steering)
        msg.drive.speed = float(speed)

        self.drive_pub.publish(msg)

    # =====================================
    # LIDAR CALLBACK
    # =====================================

    def lidar_callback(self, msg):

        now = time.time()

        dt = float(
            np.clip(now - self.last_time, 0.001, 0.05)
        )

        self.last_time = now

        # Process LiDAR
        ranges = self.preprocess_lidar(msg.ranges)

        angles = (
            msg.angle_min
            + np.arange(len(ranges)) * msg.angle_increment
        )

        # Select front area
        mask = np.abs(angles) <= self.front_angle

        front_ranges = ranges[mask]
        front_angles = angles[mask]

        if len(front_ranges) == 0:
            return

        # Front distance
        center_index = int(
            np.argmin(np.abs(front_angles))
        )

        front_distance = float(
            front_ranges[center_index]
        )

        closest_distance = float(
            np.min(front_ranges)
        )

        # Emergency stop
        if closest_distance <= self.emergency_distance:

            speed = self.smooth_speed(0.0, dt)

            self.publish_drive(
                self.last_steer,
                speed
            )

            return

        # Safety bubble
        safe_ranges = self.apply_safety_bubble(
            front_ranges,
            front_angles,
            msg.angle_increment
        )

        # Find gaps
        gaps = self.find_gaps(safe_ranges)

        if not gaps:

            speed = self.smooth_speed(0.0, dt)

            self.publish_drive(
                self.last_steer,
                speed
            )

            return

        # Select stable gap
        best_gap = self.select_gap(
            gaps,
            safe_ranges,
            front_angles
        )

        if best_gap is None:
            return

        # Select target
        raw_target, target_distance = self.select_target(
            best_gap,
            safe_ranges,
            front_angles
        )

        # Smooth target
        smooth_target = self.smooth_target_angle(
            raw_target
        )

        # Smooth steering
        steering = self.smooth_steering(
            smooth_target,
            dt
        )

        # Speed
        desired_speed = self.calculate_speed(
            steering,
            front_distance,
            target_distance
        )

        speed = self.smooth_speed(
            desired_speed,
            dt
        )

        self.prev_target = smooth_target

        self.publish_drive(
            steering,
            speed
        )

        # Debug
        if now - self.last_log_time >= 1.0:

            self.get_logger().info(
                f'Raw: {raw_target:.3f} | '
                f'Target: {smooth_target:.3f} | '
                f'Steer: {steering:.3f} | '
                f'Speed: {speed:.2f}'
            )

            self.last_log_time = now


# =====================================
# MAIN
# =====================================

def main(args=None):

    rclpy.init(args=args)

    node = ReactiveFollowGap()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.publish_drive(0.0, 0.0)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
