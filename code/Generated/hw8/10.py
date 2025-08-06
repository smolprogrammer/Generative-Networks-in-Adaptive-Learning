"""
plot_project_completion - The objective is to visualize the stages of project completion across different departments 
using a stacked bar chart. The generate_project_data function will output the percentage of project completion 
for each department at various stages. Your task is to flesh out the plot_project_completion function to illustrate these 
percentages using a stacked bar chart in matplotlib. Be sure to include labels for each stage and department, 
add a legend indicating which color corresponds to each department, and title the chart.
"""

import numpy as np
import matplotlib.pyplot as plt

DEPARTMENTS = ["Research", "Design", "Development", "Testing", "Deployment"]

def generate_project_data(n_stages):
    project_data = {stage: np.random.rand(len(DEPARTMENTS)) * 100 for stage in range(1, n_stages + 1)}
    return project_data

def plot_project_completion(project_data):
    # TODO: add implementation
    # plot a stacked bar chart with the project completion stages
    pass

# for the generated example plot
# def plot_project_completion(project_data):
#     stages = list(project_data.keys())
#     bar_width = 0.5
#     colors = ['gold', 'yellowgreen', 'lightcoral', 'lightskyblue', 'purple']

#     fig, ax = plt.subplots()

#     for i, department in enumerate(DEPARTMENTS):
#         completions = [stage_data[i] for stage_data in project_data.values()]
#         if i == 0:
#             ax.bar(stages, completions, bar_width, label=department, color=colors[i])
#             previous_values = completions
#         else:
#             ax.bar(stages, completions, bar_width, label=department, color=colors[i], bottom=previous_values)
#             previous_values = [sum(x) for x in zip(previous_values, completions)]

#     plt.show()

n_stages = 5  # Number of stages in the project
project_data = generate_project_data(n_stages)
plot_project_completion(project_data)
