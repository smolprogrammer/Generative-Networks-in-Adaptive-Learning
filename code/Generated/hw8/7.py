"""
plot_wifi_coverage - The aim is to map out wifi signal strength across different locations in a grid. 
The generate_signal_strengths function will simulate signal strength values at different coordinates. 
Your job is to complete the plot_wifi_coverage function to display these values as points on a two-dimensional plane with matplotlib, 
where the color intensity of the points represents the signal strength.
Label the x-axis as 'X-coordinate', the y-axis as 'Y-coordinate', and add a suitable title to the plot.
"""

import random
import matplotlib.pyplot as plt

def generate_signal_strengths(n, area_size, strength_range):
    points = []
    for _ in range(n):
        x = random.uniform(0, area_size)
        y = random.uniform(0, area_size)
        strength = random.uniform(*strength_range)
        points.append((x, y, strength))
    return points

def plot_wifi_coverage(points):
    # TODO: add implementation
    # plot wifi signal strengths on a 2D plane
    pass

# for the generated example plot 
# def plot_wifi_coverage(points):
#     x = [point[0] for point in points]
#     y = [point[1] for point in points]
#     strengths = [point[2] for point in points]
    
#     scatter = plt.scatter(x, y, c=strengths, cmap='Blues')
#     plt.colorbar(scatter)
#     plt.show()

n = 100
area_size = 100  # 100x100 area
strength_range = (0, 100)  # Signal strength from 0 to 100
signal_points = generate_signal_strengths(n, area_size, strength_range)
plot_wifi_coverage(signal_points)
