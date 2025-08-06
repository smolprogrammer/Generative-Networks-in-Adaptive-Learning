"""
plot_reaction_times - this task focuses on visualizing the distribution of reaction times in a simple psychology experiment 
where participants are asked to press a button as soon as they see a signal. The generate_reaction_times function 
simulates reaction times in milliseconds. Use matplotlib to visualize the frequency of reaction times as a histogram. 
Also add a horizontal line of a different color to the graph to represent the average reaction time. 
Include axis names and the title on your graph.
"""

import random
import matplotlib.pyplot as plt

def generate_reaction_times(n, interval):
    # interval is a tuple (min, max) for reaction times in milliseconds
    times = [random.randint(*interval) for _ in range(n)]
    return times

def plot_reaction_times(times):
    # TODO: add implementation
    # plot a histogram with the number of occurrences for each reaction time
    # add a horizontal line for the average reaction time
    pass

# for the generated example plot 
# def plot_reaction_times(times):
#     plt.hist(times, bins=range(min(times), max(times) + 50, 50), color='blue', edgecolor='black')
#     avg_time = sum(times) / len(times)
#     plt.axhline(y=avg_time, color='red', linestyle='-')
    
#     plt.show()

n = 500
interval = (200, 700)  # Reaction times between 200 and 700 milliseconds
reaction_times = generate_reaction_times(n, interval)
plot_reaction_times(reaction_times)
