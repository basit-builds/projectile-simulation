# Projectile Motion: With vs Without Air Resistance
# --------------------------------------------------
# Question this project answers:
#   "How much does air resistance shorten the flight of a ball,
#    and which launch angle gives the longest distance?"
#
# Idea (the analogy): we move the ball forward in tiny time steps,
# like flipping through frames of a cartoon. In each frame we ask:
# "Which forces act on the ball right now?" and nudge its speed and position a little.

import math
import matplotlib.pyplot as plt

# ---------- Settings you can change and experiment with ----------
gravity = 9.81            # m/s^2, pulls the ball down
ball_mass = 0.145         # kg (about a cricket/baseball)
ball_radius = 0.037       # m
drag_coefficient = 0.47   # typical value for a sphere
air_density = 1.2         # kg/m^3 at sea level
launch_speed = 30.0       # m/s
time_step = 0.001         # seconds per "frame" (smaller = more accurate)

# Cross-sectional area of the ball (the "face" it pushes through the air with)
ball_area = math.pi * ball_radius ** 2

# One number that bundles all the drag settings together
drag_constant = 0.5 * air_density * drag_coefficient * ball_area


def simulate_flight(launch_angle_degrees, use_air_resistance):
    """Returns lists of x and y positions for one throw."""
    angle_radians = math.radians(launch_angle_degrees)

    # Starting position and velocity
    x_position, y_position = 0.0, 0.0
    x_velocity = launch_speed * math.cos(angle_radians)
    y_velocity = launch_speed * math.sin(angle_radians)

    x_points, y_points = [x_position], [y_position]

    # Keep stepping forward until the ball hits the ground
    while y_position >= 0:
        speed = math.sqrt(x_velocity ** 2 + y_velocity ** 2)

        if use_air_resistance:
            # Drag force grows with speed squared and points against the motion
            drag_force = drag_constant * speed ** 2
            x_acceleration = -(drag_force / ball_mass) * (x_velocity / speed)
            y_acceleration = -gravity - (drag_force / ball_mass) * (y_velocity / speed)
        else:
            x_acceleration = 0.0
            y_acceleration = -gravity

        # Nudge velocity, then position (Euler's method)
        x_velocity += x_acceleration * time_step
        y_velocity += y_acceleration * time_step
        x_position += x_velocity * time_step
        y_position += y_velocity * time_step

        x_points.append(x_position)
        y_points.append(y_position)

    return x_points, y_points


# ---------- Experiment 1: compare paths at 45 degrees ----------
no_drag_x, no_drag_y = simulate_flight(45, use_air_resistance=False)
drag_x, drag_y = simulate_flight(45, use_air_resistance=True)

print(f"Range at 45 deg WITHOUT air resistance: {no_drag_x[-1]:.1f} m")
print(f"Range at 45 deg WITH air resistance:    {drag_x[-1]:.1f} m")

# ---------- Experiment 2: find the best angle with air resistance ----------
best_angle, best_range = 0, 0.0
for test_angle in range(10, 81):          # try 10 to 80 degrees
    x_points, _ = simulate_flight(test_angle, use_air_resistance=True)
    if x_points[-1] > best_range:
        best_angle, best_range = test_angle, x_points[-1]

print(f"Best angle WITH air resistance: {best_angle} deg ({best_range:.1f} m)")

# ---------- Draw the picture ----------
plt.plot(no_drag_x, no_drag_y, label="No air resistance (45°)")
plt.plot(drag_x, drag_y, label="With air resistance (45°)")
best_x, best_y = simulate_flight(best_angle, use_air_resistance=True)
plt.plot(best_x, best_y, "--", label=f"With air resistance, best angle ({best_angle}°)")
plt.xlabel("Horizontal distance (m)")
plt.ylabel("Height (m)")
plt.title("Projectile motion: how air resistance changes the flight")
plt.legend(loc="upper right")  # keep the key away from the curves
plt.grid(True)
plt.savefig("projectile_results.png", dpi=150)
plt.show()
