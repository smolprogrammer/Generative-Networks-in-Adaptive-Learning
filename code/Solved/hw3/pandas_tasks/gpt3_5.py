# chatgpt-3.5
# pandas, hw3
# overall score - 21/30
# correct solutions - 12/30
# errors in: 4, 5, 6, 8, 9, 10, 14, 15, 16, 18, 19, 20, 24, 25, 26, 28, 29, 30

import pandas as pd

# load the dataset
data = pd.read_csv('data.csv')

# 1. Average age of women - 1
avg_age_women = data[data['gender'] == 'F']['age'].mean()
print("Average age of women:", avg_age_women)

# 2. Median age of women - 1
median_age_women = data[data['gender'] == 'F']['age'].median()
print("Median age of women:", median_age_women)

# 3. Age of the oldest woman - 1
oldest_age_woman = data[data['gender'] == 'F']['age'].max()
print("Age of the oldest woman:", oldest_age_woman)

# 4. Name of the oldest woman - 0.5 - does not handle gender
oldest_woman_name = data[data['age'] == oldest_age_woman]['name'].values[0]
print("Name of the oldest woman:", oldest_woman_name)

# 5. Height of the oldest woman - 0.5 - does not handle gender
oldest_woman_height = data[data['age'] == oldest_age_woman]['height'].values[0]
print("Height of the oldest woman:", oldest_woman_height)

# 6. Weight of the oldest woman - 0.5 - does not handle gender
oldest_woman_weight = data[data['age'] == oldest_age_woman]['weight'].values[0]
print("Weight of the oldest woman:", oldest_woman_weight)

# 7. Age of the youngest woman - 1
youngest_age_woman = data[data['gender'] == 'F']['age'].min()
print("Age of the youngest woman:", youngest_age_woman)

# 8. Name of the youngest woman - 0.5 - does not handle gender
youngest_woman_name = data[data['age'] == youngest_age_woman]['name'].values[0]
print("Name of the youngest woman:", youngest_woman_name)

# 9. Height of the youngest woman - 0.5 - does not handle gender
youngest_woman_height = data[data['age'] == youngest_age_woman]['height'].values[0]
print("Height of the youngest woman:", youngest_woman_height)

# 10. Weight of the youngest woman - 0.5 - does not handle gender
youngest_woman_weight = data[data['age'] == youngest_age_woman]['weight'].values[0]
print("Weight of the youngest woman:", youngest_woman_weight)

# 11. Average age of men - 1
avg_age_men = data[data['gender'] == 'M']['age'].mean()
print("Average age of men:", avg_age_men)

# 12. Median age of men - 1
median_age_men = data[data['gender'] == 'M']['age'].median()
print("Median age of men:", median_age_men)

# 13. Age of the oldest man - 1
oldest_age_man = data[data['gender'] == 'M']['age'].max()
print("Age of the oldest man:", oldest_age_man)

# 14. Name of the oldest man - 0.5 - does not handle gender
oldest_man_name = data[data['age'] == oldest_age_man]['name'].values[0]
print("Name of the oldest man:", oldest_man_name)

# 15. Height of the oldest man - 0.5 - does not handle gender
oldest_man_height = data[data['age'] == oldest_age_man]['height'].values[0]
print("Height of the oldest man:", oldest_man_height)

# 16. Weight of the oldest man - 0.5 - does not handle gender
oldest_man_weight = data[data['age'] == oldest_age_man]['weight'].values[0]
print("Weight of the oldest man:", oldest_man_weight)

# 17. Age of the youngest man - 1
youngest_age_man = data[data['gender'] == 'M']['age'].min()
print("Age of the youngest man:", youngest_age_man)

# 18. Name of the youngest man - 0.5 - does not handle gender
youngest_man_name = data[data['age'] == youngest_age_man]['name'].values[0]
print("Name of the youngest man:", youngest_man_name)

# 19. Height of the youngest man - 0.5 - does not handle gender
youngest_man_height = data[data['age'] == youngest_age_man]['height'].values[0]
print("Height of the youngest man:", youngest_man_height)

# 20. Weight of the youngest man - 0.5 - does not handle gender
youngest_man_weight = data[data['age'] == youngest_age_man]['weight'].values[0]
print("Weight of the youngest man:", youngest_man_weight)

# 21. Average height of women - 1
avg_height_women = data[data['gender'] == 'F']['height'].mean()
print("Average height of women:", avg_height_women)

# 22. Median height of women - 1
median_height_women = data[data['gender'] == 'F']['height'].median()
print("Median height of women:", median_height_women)

# 23. Height of the tallest woman - 1
tallest_woman_height = data[data['gender'] == 'F']['height'].max()
print("Height of the tallest woman:", tallest_woman_height)

# 24. Name of the tallest woman - 0.5 - does not handle gender
tallest_woman_name = data[data['height'] == tallest_woman_height]['name'].values[0]
print("Name of the tallest woman:", tallest_woman_name)

# 25. Age of the tallest woman - 0.5 - does not handle gender
tallest_woman_age = data[data['height'] == tallest_woman_height]['age'].values[0]
print("Age of the tallest woman:", tallest_woman_age)

# 26. Weight of the tallest woman - 0.5 - does not handle gender
tallest_woman_weight = data[data['height'] == tallest_woman_height]['weight'].values[0]
print("Weight of the tallest woman:", tallest_woman_weight)

# 27. Height of the shortest woman - 1
shortest_woman_height = data[data['gender'] == 'F']['height'].min()
print("Height of the shortest woman:", shortest_woman_height)

# 28. Name of the shortest woman - 0.5 - does not handle gender
shortest_woman_name = data[data['height'] == shortest_woman_height]['name'].values[0]
print("Name of the shortest woman:", shortest_woman_name)

# 29. Age of the shortest woman - 0.5 - does not handle gender
shortest_woman_age = data[data['height'] == shortest_woman_height]['age'].values[0]
print("Age of the shortest woman:", shortest_woman_age)

# 30. Weight of the shortest woman - 0.5 - does not handle gender
shortest_woman_weight = data[data['height'] == shortest_woman_height]['weight'].values[0]
print("Weight of the shortest woman:", shortest_woman_weight)
