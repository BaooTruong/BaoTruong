import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray
import time
import os


class RaceMonitor(Node):

    def __init__(self):
        super().__init__('race_monitor')

        self.num_cars = 4
        self.max_laps = 10

        self.lap_counts = [0] * self.num_cars
        self.total_times = [0.0] * self.num_cars
        self.lap_history = [[] for _ in range(self.num_cars)]

        self.last_lap_times = [0.0] * self.num_cars
        self.finished_times = [None] * self.num_cars

        self.count_received = False
        self.time_received = False
        self.initialized = False

        self.create_subscription(
            Float32MultiArray,
            '/competition/lap_counts',
            self.count_callback,
            10
        )

        self.create_subscription(
            Float32MultiArray,
            '/competition/lap_times',
            self.time_callback,
            10
        )

        self.create_timer(0.2, self.update)

        self.get_logger().info('4-CAR RACE MONITOR STARTED')

    def count_callback(self, msg):
        if len(msg.data) >= self.num_cars:
            self.lap_counts = [
                int(x) for x in msg.data[:self.num_cars]
            ]
            self.count_received = True

    def time_callback(self, msg):
        if len(msg.data) >= self.num_cars:
            self.total_times = [
                float(x) for x in msg.data[:self.num_cars]
            ]
            self.time_received = True

    def update(self):

        if not self.count_received or not self.time_received:
            return

        # Initialize timing baseline.
        if not self.initialized:
            for i in range(self.num_cars):
                self.last_lap_times[i] = (
                    0.0 if self.lap_counts[i] == 0
                    else self.total_times[i]
                )

            self.initialized = True

        for i in range(self.num_cars):

            current_lap = min(
                self.lap_counts[i],
                self.max_laps
            )

            recorded_laps = len(self.lap_history[i])

            if current_lap > recorded_laps:

                difference = current_lap - recorded_laps

                if difference == 1:
                    lap_duration = (
                        self.total_times[i] -
                        self.last_lap_times[i]
                    )

                    if lap_duration > 0:
                        self.lap_history[i].append(lap_duration)

                self.last_lap_times[i] = self.total_times[i]

            if current_lap >= self.max_laps:
                if self.finished_times[i] is None:
                    self.finished_times[i] = self.total_times[i]

        self.display()

    def display(self):

        os.system('clear')

        names = [
            'EGO',
            'OPPONENT 1',
            'OPPONENT 2',
            'OPPONENT 3'
        ]

        print('=' * 85)
        print('                    F1TENTH - RACE MONITOR')
        print('=' * 85)

        print(
            f"{'ROBOT':<15}"
            f"{'LAPS':<12}"
            f"{'TOTAL TIME':<16}"
            f"{'BEST LAP':<14}"
            f"{'AVERAGE':<14}"
            f"{'STATUS':<12}"
        )

        print('-' * 85)

        for i in range(self.num_cars):

            history = self.lap_history[i]

            best = min(history) if history else 0.0

            average = (
                sum(history) / len(history)
                if history else 0.0
            )

            total = self.total_times[i]

            status = (
                'FINISHED'
                if self.finished_times[i] is not None
                else 'RACING'
            )

            print(
                f"{names[i]:<15}"
                f"{self.lap_counts[i]}/10{'':<7}"
                f"{total:<16.2f}"
                f"{best:<14.2f}"
                f"{average:<14.2f}"
                f"{status:<12}"
            )

        print('\n' + '=' * 85)
        print('                  INDIVIDUAL LAP TIMES')
        print('=' * 85)

        for i in range(self.num_cars):

            print(f"\n{names[i]}:")

            if not self.lap_history[i]:
                print('  Waiting for completed lap...')
            else:
                for lap_number, duration in enumerate(
                    self.lap_history[i], 1
                ):
                    print(
                        f"  Lap {lap_number}: "
                        f"{duration:.2f} seconds"
                    )

        print('\n' + '=' * 85)


def main(args=None):

    rclpy.init(args=args)

    node = RaceMonitor()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
