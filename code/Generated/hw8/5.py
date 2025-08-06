"""
plot_product_sales - the objective is to visualize the number of sales of different products throughout a week. 
The generate_sales_data function will produce the number of units sold for each product. 
Utilize matplotlib to plot a bar chart representing the quantity of each product sold. 
In addition, draw a horizontal line on the graph of a distinct color to illustrate the average number of units sold per product. 
Include axis names and the title on your graph.
"""

import random
import matplotlib.pyplot as plt

def generate_sales_data(n, interval):
    products = list(range(1, n+1))
    sales = [random.randint(*interval) for _ in products]
    return products, sales

def plot_product_sales(products, sales):
    # TODO: add implementation
    # plot a histogram showing the product sales
    # add a horizontal line for the average product sales
    pass

# for the generated example plot 
# def plot_product_sales(products, sales):
#     plt.bar(products, sales, color='blue', edgecolor='black')
#     average_sales = sum(sales) / len(sales)
#     plt.axhline(y=average_sales, color='red', linestyle='-')

#     plt.xticks(products)
#     plt.show()

n = 7  # Number of products
interval = (50, 600)  # Minimum and maximum sales per product
products, sales = generate_sales_data(n, interval)
plot_product_sales(products, sales)
