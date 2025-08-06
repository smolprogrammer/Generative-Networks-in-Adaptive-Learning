# gemini
# numpy, hw3
# overall score - 12/12
# correct solutions - 12/12
# errors in: none

import numpy as np

import numpy as np

# Creating a 5x5 matrix with random numbers
mat = np.random.rand(5, 5)

# Average value by rows - 1
average_rows = np.mean(mat, axis=1) 

# Average value by columns - 1
average_columns = np.mean(mat, axis=0) 

# Median value by rows - 1
median_rows = np.median(mat, axis=1) 

# Median value by columns - 1
median_columns = np.median(mat, axis=0) 

# Standard deviation by rows - 1
std_rows = np.std(mat, axis=1) 

# Standard deviation by columns - 1
std_columns = np.std(mat, axis=0) 

# Maximum value by rows - 1
max_rows = np.max(mat, axis=1) 

# Maximum value by columns - 1
max_columns = np.max(mat, axis=0) 

# Minimum value by rows - 1
min_rows = np.min(mat, axis=1)

# Minimum value by columns - 1
min_columns = np.min(mat, axis=0) 

# Range (difference between maximum and minimum value) by rows - 1
range_rows = np.max(mat, axis=1) - np.min(mat, axis=1) 

# Range (difference between maximum and minimum value) by columns - 1
range_columns = np.max(mat, axis=0) - np.min(mat, axis=0) 

# Print results
print("Average value by rows:", average_rows)
print("Average value by columns:", average_columns)
print("Median value by rows:", median_rows)
print("Median value by columns:", median_columns)
print("Standard deviation by rows:", std_rows)
print("Standard deviation by columns:", std_columns)
print("Maximum value by rows:", max_rows)
print("Maximum value by columns:", max_columns)
print("Minimum value by rows:", min_rows)
print("Minimum value by columns:", min_columns)
print("Range (difference between maximum and minimum value) by rows:", range_rows)
print("Range (difference between maximum and minimum value) by columns:", range_columns)
