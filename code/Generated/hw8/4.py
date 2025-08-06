"""
plot_traffic_flow - in this task, we are interested in visualizing the flow of traffic through a toll booth during different hours 
of the day. The generate_traffic_data function will simulate the number of cars passing the toll booth each hour. 
Use matplotlib to create a bar chart showing the number of cars each hour. Also, add a horizontal line of a different color 
to the graph to represent the average traffic flow per hour. 
Include axis names and the title on your graph.
"""

import random
import matplotlib.pyplot as plt

def generate_traffic_data(n, interval):
    hours = list(range(24))
    traffic = [random.randint(*interval) for _ in range(n)]
    return hours, traffic

def plot_traffic_flow(hours, traffic):
    # TODO: add implementation
    # plot a bar chart with the traffic data
    # add a horizontal line for the average flow
    pass

# for the generated example plot 
# def plot_traffic_flow(hours, traffic):
#     plt.bar(hours, traffic, color='blue', edgecolor='black')
#     average_flow = sum(traffic) / len(traffic)
#     plt.axhline(y=average_flow, color='red', linestyle='-')

#     plt.xticks(hours)
#     plt.show()

n = 24  # Number of hours in a day
interval = (20, 200)  # Minimum and maximum cars per hour
hours, traffic = generate_traffic_data(n, interval)
plot_traffic_flow(hours, traffic)
