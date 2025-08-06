"""
plot_expense_distribution - This task is about visualizing the distribution of expenses in different categories for a monthly budget. 
The generate_expenses function will create a list of expense amounts for each category. 
Your job is to complete the plot_expense_distribution function to depict this distribution using a pie chart in matplotlib.
Ensure to add a legend indicating what each color stands for (each expense category) and a title for the chart.
"""

import random
import matplotlib.pyplot as plt

CATEGORIES = ["Rent", "Food", "Utilities", "Transportation", "Entertainment", "Other"]

def generate_expenses():
    expenses = {category: random.randint(100, 1000) for category in CATEGORIES}
    return expenses

def plot_expense_distribution(expenses):
    # TODO: add implementation
    # plot a pie chart with the distribution of expenses
    # add legend and title
    pass

# for the generated example plot
# def plot_expense_distribution(expenses):
#     sizes = list(expenses.values())

#     colors = ['gold', 'yellowgreen', 'lightcoral', 'lightskyblue', 'purple', 'orange']
    
#     plt.pie(sizes, colors=colors, startangle=140)
#     plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
#     plt.show()

expenses = generate_expenses()
plot_expense_distribution(expenses)
