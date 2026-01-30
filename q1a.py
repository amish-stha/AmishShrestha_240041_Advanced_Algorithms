import math
import matplotlib.pyplot as plt

def geometric_median(sensor_locations, eps=1e-6, max_iter=1000):
    """
    Compute the geometric median (optimal hub location) using Weiszfeld's algorithm.

    The geometric median is the point that minimizes the sum of Euclidean distances
    to all given sensor locations.
    """
    
    # Edge case: if there are no sensors, return zero distance and origin
    if not sensor_locations:
        return 0.0, [0.0, 0.0]
    
    # Initial guess for the hub location:
    # Use the centroid (average of all sensor coordinates)
    hub_x = sum(x for x, y in sensor_locations) / len(sensor_locations)
    hub_y = sum(y for x, y in sensor_locations) / len(sensor_locations)
    
    # Iteratively update the hub position using Weiszfeld’s algorithm
    for _ in range(max_iter):
        numerator_x, numerator_y, denominator = 0.0, 0.0, 1e-10
        
        # Compute weighted average of sensor coordinates
        for x, y in sensor_locations:
            # Euclidean distance from current hub estimate to sensor
            dist = math.hypot(x - hub_x, y - hub_y)
            
            # Avoid division by zero when hub coincides with a sensor
            if dist < eps:
                dist = eps
            
            # Weight is inverse of distance
            weight = 1 / dist
            numerator_x += x * weight
            numerator_y += y * weight
            denominator += weight
        
        # Update hub coordinates
        new_hub_x = numerator_x / denominator
        new_hub_y = numerator_y / denominator
        
        # Check convergence: if movement is smaller than eps, stop
        if math.hypot(new_hub_x - hub_x, new_hub_y - hub_y) < eps:
            hub_x, hub_y = new_hub_x, new_hub_y
            break
        
        # Update hub position for next iteration
        hub_x, hub_y = new_hub_x, new_hub_y
    
    # Compute the minimum total distance from hub to all sensors
    total_distance = sum(
        math.hypot(x - hub_x, y - hub_y) for x, y in sensor_locations
    )
    
    return total_distance, [hub_x, hub_y]

# =======================
# Main Program
# =======================
def main():
    print("Optimal Sensor Hub Placement Program")
    
    try:
        # Read number of sensors from user
        n = int(input("Enter the number of sensors: "))
        if n <= 0:
            print("Number of sensors must be positive.")
            return
        
        sensors = []
        
        # Read coordinates for each sensor
        for i in range(n):
            while True:
                coords = input(f"Enter coordinates for sensor {i+1} (x y): ").split()
                
                # Validate that exactly two values are entered
                if len(coords) != 2:
                    print("Please enter exactly two numbers for x and y.")
                    continue
                
                try:
                    # Convert input values to float
                    x, y = map(float, coords)
                    sensors.append([x, y])
                    break
                except ValueError:
                    print("Invalid numbers. Try again.")
        
        # Compute optimal hub location and minimum total distance
        total_dist, hub = geometric_median(sensors)
        
        # Display results with formatted output
        print(f"\nOptimal Hub Location: [{hub[0]:.5f}, {hub[1]:.5f}]")
        print(f"Minimum Total Distance to Sensors: {total_dist:.5f}")
        
        # Ask user if they want to visualize the result
        plot_choice = input(
            "Do you want to see a plot of sensors and hub? (yes/no): "
        ).strip().lower()
        
        if plot_choice in ['yes', 'y']:
            plt.figure(figsize=(8,6))
            
            # Plot sensor locations
            x_coords = [s[0] for s in sensors]
            y_coords = [s[1] for s in sensors]
            plt.scatter(x_coords, y_coords, s=100, label='Sensors')
            
            # Plot hub location
            plt.scatter(hub[0], hub[1], marker='*', s=200, label='Hub')
            
            # Draw dashed lines from hub to each sensor
            for x, y in sensors:
                plt.plot([hub[0], x], [hub[1], y], linestyle='--')
            
            plt.title("Optimal Sensor Hub Placement")
            plt.xlabel("X coordinate")
            plt.ylabel("Y coordinate")
            plt.grid(True)
            plt.legend()
            plt.show()
    
    except ValueError:
        print("Invalid input. Please enter numeric values.")

# Program entry point
if __name__ == "__main__":
    main()
