import math
import random
import statistics
import matplotlib.pyplot as plt
import numpy as np

random.seed(42)
# Physical constants and nominal launch conditions

gravity = 9.81
velocity = 20
angle_degrees = 45

mass = 1.0
drag_coefficient = 0.47
air_density = 1.225
cross_sectional_area = 0.01
time_step = 0.01

# Nominal trajectory without aerodynamic drag

angle_radians = math.radians(angle_degrees)

horizontal_velocity = velocity * math.cos(angle_radians)
vertical_velocity = velocity * math.sin(angle_radians)

time = 0
y = 0

x_values = []
y_values = []

while y >= 0:
    x = horizontal_velocity * time
    y = vertical_velocity * time - 0.5 * gravity * time**2

    if y < 0:
        break

    x_values.append(x)
    y_values.append(y)

    time = time + 0.1

plt.plot(x_values, y_values)

plt.xlabel("Horizontal Distance (m)")
plt.ylabel("Height (m)")
plt.title("Projectile Trajectory")

plt.grid()

maximum_height = max(y_values)
range_distance = max(x_values)
flight_time = time

print("Maximum height:", round(maximum_height, 2), "m")
print("Range:", round(range_distance, 2), "m")
print("Flight time:", round(flight_time, 2), "s")

plt.show()

# Monte Carlo simulation without aerodynamic drag

velocities = []
angles = []
ranges = []
maximum_heights = []
flight_times = []
all_trajectories = []

for i in range(1000):
    test_velocity = random.gauss(20, 1)
    test_angle = random.gauss(45, 2)
    velocities.append(test_velocity)
    angles.append(test_angle)

    test_angle_radians = math.radians(test_angle)

    test_horizontal_velocity = test_velocity * math.cos(test_angle_radians)
    test_vertical_velocity = test_velocity * math.sin(test_angle_radians)

    test_time = 0
    test_y = 0
    test_x = 0
    last_valid_x = 0
    test_maximum_height = 0
    trajectory_x = []
    trajectory_y = []

    while True:
        test_x = test_horizontal_velocity * test_time
        test_y = test_vertical_velocity * test_time - 0.5 * gravity * test_time**2
        if test_y > test_maximum_height:
            test_maximum_height = test_y

        if test_y < 0:
            break

        trajectory_x.append(test_x)
        trajectory_y.append(test_y)

        last_valid_x = test_x     
        test_time = test_time + 0.1

    ranges.append(last_valid_x)
    maximum_heights.append(test_maximum_height)
    flight_times.append(test_time)
    all_trajectories.append((trajectory_x, trajectory_y))

# Calculate 90% trajectory uncertainty bounds

x_common = np.linspace(0, max(ranges), 200)

interpolated_heights = []

for trajectory_x, trajectory_y in all_trajectories:
    heights = np.interp(
        x_common,
        trajectory_x,
        trajectory_y,
        left=np.nan,
        right=np.nan
    )

    interpolated_heights.append(heights)

# Analyze and visualize no-drag simulation results

interpolated_heights = np.array(interpolated_heights)
lower_bound = np.nanpercentile(interpolated_heights, 5, axis=0)
upper_bound = np.nanpercentile(interpolated_heights, 95, axis=0)

print("Average range:", round(sum(ranges) / len(ranges), 2), "m")
print("Minimum range:", round(min(ranges), 2), "m")
print("Maximum range:", round(max(ranges), 2), "m")

print("Average maximum height:", round(sum(maximum_heights) / len(maximum_heights), 2), "m")
print("Average flight time:", round(sum(flight_times) / len(flight_times), 2), "s")

velocity_correlation = statistics.correlation(velocities, ranges)
angle_correlation = statistics.correlation(angles, ranges)

standard_deviation = statistics.stdev(ranges)
print("Standard deviation:", round(standard_deviation, 2), "m")

print("Velocity correlation with range:", round(velocity_correlation, 3))
print("Angle correlation with range:", round(angle_correlation, 3))

plt.hist(ranges, bins=30)

plt.xlabel("Range (m)")
plt.ylabel("Number of Simulations")
plt.title("Monte Carlo Range Distribution")

plt.grid()

plt.show()

plt.scatter(velocities, ranges)

plt.xlabel("Initial Velocity (m/s)")
plt.ylabel("Range (m)")
plt.title("Sensitivity of Range to Initial Velocity")

plt.grid()

plt.show()

plt.scatter(angles, ranges)

plt.xlabel("Launch Angle (degrees)")
plt.ylabel("Range (m)")
plt.title("Sensitivity of Range to Launch Angle")

plt.grid()

plt.show()

plt.plot(x_values, y_values, label="Nominal Trajectory")

plt.fill_between(
    x_common,
    lower_bound,
    upper_bound,
    alpha=0.3,
    label="90% Uncertainty Band"
)

plt.xlabel("Horizontal Distance (m)")
plt.ylabel("Height (m)")
plt.title("Projectile Trajectory with Uncertainty Bounds")

plt.legend()
plt.grid()

plt.show()

# Numerically integrate a trajectory with quadratic aerodynamic drag

def simulate_with_drag(test_velocity, test_angle, test_drag_coefficient):
    test_angle_radians = math.radians(test_angle)

    x = 0
    y = 0

    vx = test_velocity * math.cos(test_angle_radians)
    vy = test_velocity * math.sin(test_angle_radians)

    time = 0
    maximum_height = 0
    last_valid_x = 0
    while y >= 0:
        speed = math.sqrt(vx**2 + vy**2)

        drag_force = (
            0.5
            * air_density
            * test_drag_coefficient
            * cross_sectional_area
            * speed**2
        )

        ax = -(drag_force / mass) * (vx / speed)
        ay = -gravity - (drag_force / mass) * (vy / speed)

        vx = vx + ax * time_step
        vy = vy + ay * time_step

        x = x + vx * time_step
        y = y + vy * time_step

        if y > maximum_height:
            maximum_height = y

        if y >= 0:
            last_valid_x = x

        time = time + time_step
    return last_valid_x, maximum_height, time

# Monte Carlo simulation with aerodynamic drag

drag_ranges = []
drag_heights = []
drag_flight_times = []
drag_velocities = []
drag_angles = []
drag_coefficients = []

for i in range(1000):
    test_velocity = random.gauss(20, 1)
    test_angle = random.gauss(45, 2)
    test_drag_coefficient = random.gauss(0.47, 0.03)

    test_range, test_height, test_flight_time = simulate_with_drag(
        test_velocity,
        test_angle,
        test_drag_coefficient
    )

    drag_velocities.append(test_velocity)
    drag_angles.append(test_angle)
    drag_ranges.append(test_range)
    drag_heights.append(test_height)
    drag_flight_times.append(test_flight_time)
    drag_coefficients.append(test_drag_coefficient)

drag_average_range = sum(drag_ranges) / len(drag_ranges)
drag_average_height = sum(drag_heights) / len(drag_heights)
drag_average_flight_time = sum(drag_flight_times) / len(drag_flight_times)
drag_standard_deviation = statistics.stdev(drag_ranges)

print("Drag Monte Carlo average range:", round(drag_average_range, 2), "m")
print("Drag Monte Carlo minimum range:", round(min(drag_ranges), 2), "m")
print("Drag Monte Carlo maximum range:", round(max(drag_ranges), 2), "m")
print("Drag Monte Carlo average maximum height:", round(drag_average_height, 2), "m")
print("Drag Monte Carlo average flight time:", round(drag_average_flight_time, 2), "s")
print("Drag Monte Carlo range standard deviation:", round(drag_standard_deviation, 2), "m")

drag_velocity_correlation = statistics.correlation(drag_velocities, drag_ranges)
drag_angle_correlation = statistics.correlation(drag_angles, drag_ranges)
drag_coefficient_correlation = statistics.correlation(drag_coefficients, drag_ranges)

print("Drag velocity correlation with range:", round(drag_velocity_correlation, 3))
print("Drag angle correlation with range:", round(drag_angle_correlation, 3))
print("Drag coefficient correlation with range:", round(drag_coefficient_correlation, 3))

parameter_names = ["Velocity", "Launch Angle", "Drag Coefficient"]

# Sensitivity analysis for uncertain launch and aerodynamic parameters

correlations = [
    abs(drag_velocity_correlation),
    abs(drag_angle_correlation),
    abs(drag_coefficient_correlation)
]

plt.bar(parameter_names, correlations)

plt.xlabel("Input Parameter")
plt.ylabel("Absolute Correlation with Range")
plt.title("Parameter Sensitivity Analysis")

plt.grid(axis="y")

plt.show()
