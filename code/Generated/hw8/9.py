"""
plot_energy_consumption - In this task, the goal is to visualize the share of different energy sources in total energy consumption 
using a pie chart. The generate_energy_data function provides a dictionary of energy sources and their corresponding consumption values.
You need to implement the plot_energy_consumption function that uses matplotlib to create a pie chart illustrating this information. 
Include a legend that shows the energy source corresponding to each color in the pie chart, as well as a descriptive title.
"""

import random
import matplotlib.pyplot as plt

ENERGY_SOURCES = ["Coal", "Natural Gas", "Nuclear", "Renewable", "Oil"]

def generate_energy_data():
    energy_data = {source: random.randint(500, 10000) for source in ENERGY_SOURCES}
    return energy_data

def plot_energy_consumption(energy_data):
    # TODO: add implementation
    # plot a pie chart with the share of each energy source
    # add legend and title
    pass

# for the generated example plot
# def plot_energy_consumption(energy_data):
#     sizes = list(energy_data.values())
#     colors = ['slateblue', 'lightgreen', 'yellow', 'orange', 'brown']
    
#     plt.pie(sizes, colors=colors, startangle=210)
#     plt.axis('equal')
#     plt.show()

energy_data = generate_energy_data()
plot_energy_consumption(energy_data)
