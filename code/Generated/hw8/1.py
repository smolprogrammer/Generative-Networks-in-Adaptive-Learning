"""
plot_sqrt_estimations - when you divide each number in a sequence of squares by its predecessor (starting from 2), 
the result converges to 2. This is a simple illustration of how a quotient of successive terms in a sequence can approach a limit. 
Implement the get_sqrt_estimations function that you've already written to generate this sequence. Visualize the change 
in these estimates and add a horizontal line of a different color to represent the true value of 2. Don't forget to add 
the names of the axes and the graph.
"""

import matplotlib.pyplot as plt

def get_sqrt_estimations(n):
    estimates = []
    for i in range(2, n+1):
        estimates.append(i**2 / (i-1)**2)
    return estimates

def plot_sqrt_estimations(estimates):
    # TODO: add implementation
    # plot estimates and real value of 2
    # name axes and add title to the graph
    pass

# for the generated example plot 
# def plot_sqrt_estimations(estimates):
#     plt.plot(estimates, color='b')
#     plt.axhline(y=2, color='g', linestyle='-')

#     plt.show()

n = 20
sqrt_estimates = get_sqrt_estimations(n)
print(sqrt_estimates)
plot_sqrt_estimations(sqrt_estimates)
