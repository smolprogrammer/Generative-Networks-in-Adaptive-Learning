"""
plot_seismic_activity - This task focuses on visualizing seismic activity data on a two-dimensional plane, 
where each point represents the location of a seismic event. Use the generate_seismic_data function 
to generate a set of points where the x-coordinate represents the longitude and the y-coordinate represents the latitude. 
Complete the plot_seismic_activity function to visualize these points using matplotlib. 
Remember to label the x-axis as 'Longitude', the y-axis as 'Latitude', and give the plot a title.
"""

import random
import matplotlib.pyplot as plt

def generate_seismic_data(n, long_range, lat_range):
    seismic_points = [(random.uniform(*long_range), random.uniform(*lat_range)) for _ in range(n)]
    return seismic_points

def plot_seismic_activity(seismic_points):
    # TODO: add implementation
    # plot seismic activity points on a 2D plane
    pass

# for the generated example plot 
# def plot_seismic_activity(seismic_points):
#     x = [point[0] for point in seismic_points]
#     y = [point[1] for point in seismic_points]
    
#     plt.scatter(x, y, color='blue', edgecolor='black')

#     plt.show()

# Longitude range could be from -180 to 180 and latitude range from -90 to 90
n = 100
long_range = (-180, 180)
lat_range = (-90, 90)
seismic_points = generate_seismic_data(n, long_range, lat_range)
plot_seismic_activity(seismic_points)
