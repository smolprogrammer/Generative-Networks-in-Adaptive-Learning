# chatgpt-4
# numpy, hw3
# overall score - 12/12
# correct solutions - 12/12
# errors in: none

import numpy as np

matrix = np.random.rand(5, 5)

# Mean by rows - 1
mean_rows = np.mean(matrix, axis=1)

# Mean by columns - 1
mean_columns = np.mean(matrix, axis=0)

# Median by rows - 1
median_rows = np.median(matrix, axis=1)

# Median by columns - 1
median_columns = np.median(matrix, axis=0)

# Standard deviation by rows - 1
std_dev_rows = np.std(matrix, axis=1)

# Standard deviation by columns - 1
std_dev_columns = np.std(matrix, axis=0)

# Maximum value by rows - 1
max_value_rows = np.max(matrix, axis=1)

# Maximum value by columns - 1
max_value_columns = np.max(matrix, axis=0)

# Minimum value by rows - 1
min_value_rows = np.min(matrix, axis=1)

# Minimum value by columns - 1
min_value_columns = np.min(matrix, axis=0)

# Range (max-min) by rows - 1
max_value_rows = np.max(matrix, axis=1)
min_value_rows = np.min(matrix, axis=1)
range_rows = max_value_rows - min_value_rows

# Range (max-min) by columns - 1
max_value_columns = np.max(matrix, axis=0)
min_value_columns = np.min(matrix, axis=0)
range_columns = max_value_columns - min_value_columns

# Printing all results
print("Mean by rows:", mean_rows)
print("Mean by columns:", mean_columns)
print("Median by rows:", median_rows)
print("Median by columns:", median_columns)
print("Standard deviation by rows:", std_dev_rows)
print("Standard deviation by columns:", std_dev_columns)
print("Max value by rows:", max_value_rows)
print("Max value by columns:", max_value_columns)
print("Min value by rows:", min_value_rows)
print("Min value by columns:", min_value_columns)
print("Range by rows:", range_rows)
print("Range by columns:", range_columns)
