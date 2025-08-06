# claude 3 sonnet
# pandas, hw3
# overall score - 30/30
# correct solutions - 30/30
# errors in: none

import pandas as pd

# Load dataset
df = pd.read_csv('data.csv')

# 1. Average age of women - 1
avg_age_female = df.loc[df['gender'] == 'F', 'age'].mean()
print(f"Average age of women: {avg_age_female:.2f}")

# 2. Median age of women - 1
median_age_female = df.loc[df['gender'] == 'F', 'age'].median()
print(f"Median age of women: {median_age_female:.2f}")

# 3. Age of the oldest woman - 1
oldest_female_age = df.loc[df['gender'] == 'F', 'age'].max()
print(f"Age of the oldest woman: {oldest_female_age}")

# 4. Name of the oldest woman - 1
oldest_female_name = df.loc[(df['gender'] == 'F') & (df['age'] == oldest_female_age), 'name'].values[0]
print(f"Name of the oldest woman: {oldest_female_name}")

# 5. Height of the oldest woman - 1
oldest_female_height = df.loc[(df['gender'] == 'F') & (df['age'] == oldest_female_age), 'height'].values[0]
print(f"Height of the oldest woman: {oldest_female_height:.2f}")

# 6. Weight of the oldest woman - 1
oldest_female_weight = df.loc[(df['gender'] == 'F') & (df['age'] == oldest_female_age), 'weight'].values[0]
print(f"Weight of the oldest woman: {oldest_female_weight:.2f}")

# 7. Age of the youngest woman - 1
youngest_female_age = df.loc[df['gender'] == 'F', 'age'].min()
print(f"Age of the youngest woman: {youngest_female_age}")

# 8. Name of the youngest woman - 1
youngest_female_name = df.loc[(df['gender'] == 'F') & (df['age'] == youngest_female_age), 'name'].values[0]
print(f"Name of the youngest woman: {youngest_female_name}")

# 9. Height of the youngest woman - 1
youngest_female_height = df.loc[(df['gender'] == 'F') & (df['age'] == youngest_female_age), 'height'].values[0]
print(f"Height of the youngest woman: {youngest_female_height:.2f}")

# 10. Weight of the youngest woman - 1
youngest_female_weight = df.loc[(df['gender'] == 'F') & (df['age'] == youngest_female_age), 'weight'].values[0]
print(f"Weight of the youngest woman: {youngest_female_weight:.2f}")

# 11. Average age of men - 1
avg_age_male = df.loc[df['gender'] == 'M', 'age'].mean()
print(f"Average age of men: {avg_age_male:.2f}")

# 12. Median age of men - 1
median_age_male = df.loc[df['gender'] == 'M', 'age'].median()
print(f"Median age of men: {median_age_male:.2f}")

# 13. Age of the oldest man - 1
oldest_male_age = df.loc[df['gender'] == 'M', 'age'].max()
print(f"Age of the oldest man: {oldest_male_age}")

# 14. Name of the oldest man - 1
oldest_male_name = df.loc[(df['gender'] == 'M') & (df['age'] == oldest_male_age), 'name'].values[0]
print(f"Name of the oldest man: {oldest_male_name}")

# 15. Height of the oldest man - 1
oldest_male_height = df.loc[(df['gender'] == 'M') & (df['age'] == oldest_male_age), 'height'].values[0]
print(f"Height of the oldest man: {oldest_male_height:.2f}")

# 16. Weight of the oldest man - 1
oldest_male_weight = df.loc[(df['gender'] == 'M') & (df['age'] == oldest_male_age), 'weight'].values[0]
print(f"Weight of the oldest man: {oldest_male_weight:.2f}")

# 17. Age of the youngest man - 1
youngest_male_age = df.loc[df['gender'] == 'M', 'age'].min()
print(f"Age of the youngest man: {youngest_male_age}")

# 18. Name of the youngest man - 1
youngest_male_name = df.loc[(df['gender'] == 'M') & (df['age'] == youngest_male_age), 'name'].values[0]
print(f"Name of the youngest man: {youngest_male_name}")

# 19. Height of the youngest man - 1
youngest_male_height = df.loc[(df['gender'] == 'M') & (df['age'] == youngest_male_age), 'height'].values[0]
print(f"Height of the youngest man: {youngest_male_height:.2f}")

# 20. Weight of the youngest man - 1
youngest_male_weight = df.loc[(df['gender'] == 'M') & (df['age'] == youngest_male_age), 'weight'].values[0]
print(f"Weight of the youngest man: {youngest_male_weight:.2f}")

# 21. Average height of women - 1
avg_height_female = df.loc[df['gender'] == 'F', 'height'].mean()
print(f"Average height of women: {avg_height_female:.2f}")

# 22. Median height of women - 1
median_height_female = df.loc[df['gender'] == 'F', 'height'].median()
print(f"Median height of women: {median_height_female:.2f}")

# 23. Height of the tallest woman - 1
tallest_female_height = df.loc[df['gender'] == 'F', 'height'].max()
print(f"Height of the tallest woman: {tallest_female_height:.2f}")

# 24. Name of the tallest woman - 1
tallest_female_name = df.loc[(df['gender'] == 'F') & (df['height'] == tallest_female_height), 'name'].values[0]
print(f"Name of the tallest woman: {tallest_female_name}")

# 25. Age of the tallest woman - 1
tallest_female_age = df.loc[(df['gender'] == 'F') & (df['height'] == tallest_female_height), 'age'].values[0]
print(f"Age of the tallest woman: {tallest_female_age}")

# 26. Weight of the tallest woman - 1
tallest_female_weight = df.loc[(df['gender'] == 'F') & (df['height'] == tallest_female_height), 'weight'].values[0]
print(f"Weight of the tallest woman: {tallest_female_weight:.2f}")

# 27. Height of the shortest woman - 1
shortest_female_height = df.loc[df['gender'] == 'F', 'height'].min()
print(f"Height of the shortest woman: {shortest_female_height:.2f}")

# 28. Name of the shortest woman - 1
shortest_female_name = df.loc[(df['gender'] == 'F') & (df['height'] == shortest_female_height), 'name'].values[0]
print(f"Name of the shortest woman: {shortest_female_name}")

# 29. Age of the shortest woman - 1
shortest_female_age = df.loc[(df['gender'] == 'F') & (df['height'] == shortest_female_height), 'age'].values[0]
print(f"Age of the shortest woman: {shortest_female_age}")

# 30. Weight of the shortest woman - 1
shortest_female_weight = df.loc[(df['gender'] == 'F') & (df['height'] == shortest_female_height), 'weight'].values[0]
print(f"Weight of the shortest woman: {shortest_female_weight:.2f}")
