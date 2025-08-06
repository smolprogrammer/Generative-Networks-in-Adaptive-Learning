# claude 3 sonnet
# numpy, hw3
# overall score - 12/12
# correct solutions - 12/12
# errors in: none

import numpy as np

# Generate a 5x5 random matrix
matrix = np.random.rand(5, 5)

# 1. Mean row-wise - 1
row_means = np.mean(matrix, axis=1)
print("Row-wise means:", row_means)

# 2. Mean column-wise - 1
col_means = np.mean(matrix, axis=0)
print("Column-wise means:", col_means)

# 3. Median row-wise - 1
row_medians = np.median(matrix, axis=1)
print("Row-wise medians:", row_medians)

# 4. Median column-wise - 1
col_medians = np.median(matrix, axis=0)
print("Column-wise medians:", col_medians)

# 5. Standard deviation row-wise - 1
row_stds = np.std(matrix, axis=1)
print("Row-wise standard deviations:", row_stds)

# 6. Standard deviation column-wise - 1
col_stds = np.std(matrix, axis=0)
print("Column-wise standard deviations:", col_stds)

# 7. Maximum row-wise - 1
row_maxs = np.max(matrix, axis=1)
print("Row-wise maximums:", row_maxs)

# 8. Maximum column-wise - 1
col_maxs = np.max(matrix, axis=0)
print("Column-wise maximums:", col_maxs)

# 9. Minimum row-wise - 1
row_mins = np.min(matrix, axis=1)
print("Row-wise minimums:", row_mins)

# 10. Minimum column-wise - 1
col_mins = np.min(matrix, axis=0)
print("Column-wise minimums:", col_mins)

# 11. Range (max - min) row-wise - 1
row_ranges = row_maxs - row_mins
print("Row-wise ranges:", row_ranges)

# 12. Range (max - min) column-wise - 1
col_ranges = col_maxs - col_mins
print("Column-wise ranges:", col_ranges)
