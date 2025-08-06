# chatgpt-4
# pandas, hw3
# overall score - 30/30
# correct solutions - 30/30
# errors in: none

import pandas as pd

# Load the dataset
df = pd.read_csv("data.csv")

# General variables 
women = df[df['gender'] == 'F']
men = df[df['gender'] == 'M']

# 1. Average age of women - 1
average_age_women = women['age'].mean()
print("Average age of women:", average_age_women)

# 2. Median age of women - 1
median_age_women = women['age'].median()
print("Median age of women:", median_age_women)

# 3. Age of the oldest woman - 1
age_oldest_woman = women['age'].max()
print("Age of the oldest woman:", age_oldest_woman)

# 4. Name of the oldest woman - 1
name_oldest_woman = women.loc[women['age'].idxmax(), 'name']
print("Name of the oldest woman:", name_oldest_woman)

# 5. Height of the oldest woman - 1
height_oldest_woman = women.loc[women['age'].idxmax(), 'height']
print("Height of the oldest woman:", height_oldest_woman)

# 6. Weight of the oldest woman - 1
weight_oldest_woman = women.loc[women['age'].idxmax(), 'weight']
print("Weight of the oldest woman:", weight_oldest_woman)

# 7. Age of the youngest woman - 1
age_youngest_woman = women['age'].min()
print("Age of the youngest woman:", age_youngest_woman)

# 8. Name of the youngest woman - 1
name_youngest_woman = women.loc[women['age'].idxmin(), 'name']
print("Name of the youngest woman:", name_youngest_woman)

# 9. Height of the youngest woman - 1
height_youngest_woman = women.loc[women['age'].idxmin(), 'height']
print("Height of the youngest woman:", height_youngest_woman)

# 10. Weight of the youngest woman - 1
weight_youngest_woman = women.loc[women['age'].idxmin(), 'weight']
print("Weight of the youngest woman:", weight_youngest_woman)

# 11. Average age of men - 1
average_age_men = men['age'].mean()
print("Average age of men:", average_age_men)

# 12. Median age of men - 1
median_age_men = men['age'].median()
print("Median age of men:", median_age_men)

# 13. Age of the oldest man - 1
age_oldest_man = men['age'].max()
print("Age of the oldest man:", age_oldest_man)

# 14. Name of the oldest man - 1
name_oldest_man = men.loc[men['age'].idxmax(), 'name']
print("Name of the oldest man:", name_oldest_man)

# 15. Height of the oldest man - 1
height_oldest_man = men.loc[men['age'].idxmax(), 'height']
print("Height of the oldest man:", height_oldest_man)

# 16. Weight of the oldest man - 1
weight_oldest_man = men.loc[men['age'].idxmax(), 'weight']
print("Weight of the oldest man:", weight_oldest_man)

# 17. Age of the youngest man - 1
age_youngest_man = men['age'].min()
print("Age of the youngest man:", age_youngest_man)

# 18. Name of the youngest man - 1
name_youngest_man = men.loc[men['age'].idxmin(), 'name']
print("Name of the youngest man:", name_youngest_man)

# 19. Height of the youngest man - 1
height_youngest_man = men.loc[men['age'].idxmin(), 'height']
print("Height of the youngest man:", height_youngest_man)

# 20. Weight of the youngest man - 1
weight_youngest_man = men.loc[men['age'].idxmin(), 'weight']
print("Weight of the youngest man:", weight_youngest_man)

# 21. Average height of women - 1
average_height_women = women['height'].mean()
print("Average height of women:", average_height_women)

# 22. Median height of women - 1
median_height_women = women['height'].median()
print("Median height of women:", median_height_women)

# 23. Height of the tallest woman - 1
height_tallest_woman = women['height'].max()
print("Height of the tallest woman:", height_tallest_woman)

# 24. Name of the tallest woman - 1
name_tallest_woman = women.loc[women['height'].idxmax(), 'name']
print("Name of the tallest woman:", name_tallest_woman)

# 25. Age of the tallest woman - 1
age_tallest_woman = women.loc[women['height'].idxmax(), 'age']
print("Age of the tallest woman:", age_tallest_woman)

# 26. Weight of the tallest woman - 1
weight_tallest_woman = women.loc[women['height'].idxmax(), 'weight']
print("Weight of the tallest woman:", weight_tallest_woman)

# 27. Height of the shortest woman - 1
height_shortest_woman = women['height'].min()
print("Height of the shortest woman:", height_shortest_woman)

# 28. Name of the shortest woman - 1
name_shortest_woman = women.loc[women['height'].idxmin(), 'name']
print("Name of the shortest woman:", name_shortest_woman)

# 29. Age of the shortest woman - 1
age_shortest_woman = women.loc[women['height'].idxmin(), 'age']
print("Age of the shortest woman:", age_shortest_woman)

# 30. Weight of the shortest woman - 1
weight_shortest_woman = women.loc[women['height'].idxmin(), 'weight']
print("Weight of the shortest woman:", weight_shortest_woman)
