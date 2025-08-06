# chatgpt-3.5
# numpy, hw3
# overall score - 12/12
# correct solutions - 12/12
# errors in: none

import numpy as np

matrix = np.random.rand(5, 5)

import numpy as np

# - Average value per row - 1
row_avg = np.mean(matrix, axis=1)
print("Average value per row:", row_avg)

# - Average value per column - 1
col_avg = np.mean(matrix, axis=0)
print("Average value per column:", col_avg)

# - Median value per row - 1
row_median = np.median(matrix, axis=1)
print("Median value per row:", row_median)

# - Median value per column - 1
col_median = np.median(matrix, axis=0)
print("Median value per column:", col_median)

# - Standard deviation per row - 1
row_std = np.std(matrix, axis=1)
print("Standard deviation per row:", row_std)

# - Standard deviation per column - 1
col_std = np.std(matrix, axis=0)
print("Standard deviation per column:", col_std)

# - Maximum value per row - 1
row_max = np.max(matrix, axis=1)
print("Maximum value per row:", row_max)

# - Maximum value per column - 1
col_max = np.max(matrix, axis=0)
print("Maximum value per column:", col_max)

# - Minimum value per row - 1
row_min = np.min(matrix, axis=1)
print("Minimum value per row:", row_min)

# - Minimum value per column - 1
col_min = np.min(matrix, axis=0)
print("Minimum value per column:", col_min)

# - Variance (difference between maximum and minimum value) per row - 1
row_variance = np.max(matrix, axis=1) - np.min(matrix, axis=1)
print("Variance per row:", row_variance)

# - Variance (difference between maximum and minimum value) per column - 1
col_variance = np.max(matrix, axis=0) - np.min(matrix, axis=0)
print("Variance per column:", col_variance)
