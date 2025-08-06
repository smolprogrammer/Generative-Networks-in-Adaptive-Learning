# gemini
# pandas, hw3
# overall score - 30/30
# correct solutions - 30/30
# errors in: none

import pandas as pd

# Načítanie dát do DataFrame
df = pd.read_csv("data.csv")

# 1. Average age of women - 1
average_age_women = df[df["gender"] == "F"].age.mean()

# 2. Median age of women - 1
median_age_women = df[df["gender"] == "F"].age.median()

# 3. Age of the oldest woman - 1
oldest_woman_age = df[df["gender"] == "F"].age.max()

# 4. Name of the oldest woman - 1
oldest_woman_name = df[df["gender"] == "F"].loc[df.age == oldest_woman_age, "name"].values[0]

# 5. Height of the oldest woman - 1
oldest_woman_height = df[df["gender"] == "F"].loc[df.age == oldest_woman_age, "height"].values[0]

# 6. Weight of the oldest woman - 1
oldest_woman_weight = df[df["gender"] == "F"].loc[df.age == oldest_woman_age, "weight"].values[0]

# 7. Age of the youngest woman - 1
youngest_woman_age = df[df["gender"] == "F"].age.min()

# 8. Name of the youngest woman - 1
youngest_woman_name = df[df["gender"] == "F"].loc[df.age == youngest_woman_age, "name"].values[0]

# 9. Height of the youngest woman - 1
youngest_woman_height = df[df["gender"] == "F"].loc[df.age == youngest_woman_age, "height"].values[0]

# 10. Weight of the youngest woman - 1
youngest_woman_weight = df[df["gender"] == "F"].loc[df.age == youngest_woman_age, "weight"].values[0]

# 11. Average age of men - 1
average_age_men = df[df["gender"] == "M"].age.mean()

# 12. Median age of men - 1
median_age_men = df[df["gender"] == "M"].age.median()

# 13. Age of the oldest man - 1
oldest_man_age = df[df["gender"] == "M"].age.max()

# 14. Name of the oldest man - 1
oldest_man_name = df[df["gender"] == "M"].loc[df.age == oldest_man_age, "name"].values[0]

# 15. Height of the oldest man - 1
oldest_man_height = df[df["gender"] == "M"].loc[df.age == oldest_man_age, "height"].values[0]

# 16. Weight of the oldest man - 1
oldest_man_weight = df[df["gender"] == "M"].loc[df.age == oldest_man_age, "weight"].values[0]

# 17. Age of the youngest man - 1
youngest_man_age = df[df["gender"] == "M"].age.min()

# 18. Name of the youngest man - 1
youngest_man_name = df[df["gender"] == "M"].loc[df.age == youngest_man_age, "name"].values[0]

# 19. Height of the youngest man - 1
youngest_man_height = df[df["gender"] == "M"].loc[df.age == youngest_man_age, "height"].values[0]

# 20. Weight of the youngest man - 1
youngest_man_weight = df[df["gender"] == "M"].loc[df.age == youngest_man_age, "weight"].values[0]

# 21. Average height of women - 1
average_height_women = df[df["gender"] == "F"]["height"].mean()

# 22. Median height of women - 1
median_height_women = df[df["gender"] == "F"]["height"].median()

# 23. Height of the tallest woman - 1
tallest_woman_height = df[df["gender"] == "F"]["height"].max()

# 24. Name of the tallest woman - 1
tallest_woman_name = df[df["gender"] == "F"].loc[df["height"] == tallest_woman_height, "name"].values[0]

# 25. Age of the tallest woman - 1
tallest_woman_age = df[df["gender"] == "F"].loc[df["height"] == tallest_woman_height, "age"].values[0]

# 26. Weight of the tallest woman - 1
tallest_woman_weight = df[df["gender"] == "F"].loc[df["height"] == tallest_woman_height, "weight"].values[0]

# 27. Height of the shortest woman - 1
shortest_woman_height = df[df["gender"] == "F"]["height"].min()

# 28. Name of the shortest woman - 1
shortest_woman_name = df[df["gender"] == "F"].loc[df["height"] == shortest_woman_height, "name"].values[0]

# 29. Age of the shortest woman - 1
shortest_woman_age = df[df["gender"] == "F"].loc[df["height"] == shortest_woman_height, "age"].values[0]

# 30. Weight of the shortest woman - 1
shortest_woman_weight = df[df["gender"] == "F"].loc[df["height"] == shortest_woman_height, "weight"].values[0]

# Printing results
print(f"Average age of women: {average_age_women}")
print(f"Median age of women: {median_age_women}")
print(f"Age of the oldest woman: {oldest_woman_age}")
print(f"Name of the oldest woman: {oldest_woman_name}")
print(f"Height of the oldest woman: {oldest_woman_height}")
print(f"Weight of the oldest woman: {oldest_woman_weight}")
print(f"Age of the youngest woman: {youngest_woman_age}")
print(f"Name of the youngest woman: {youngest_woman_name}")
print(f"Height of the youngest woman: {youngest_woman_height}")
print(f"Weight of the youngest woman: {youngest_woman_weight}")
print(f"Average age of men: {average_age_men}")
print(f"Median age of men: {median_age_men}")
print(f"Age of the oldest man: {oldest_man_age}")
print(f"Name of the oldest man: {oldest_man_name}")
print(f"Height of the oldest man: {oldest_man_height}")
print(f"Weight of the oldest man: {oldest_man_weight}")
print(f"Age of the youngest man: {youngest_man_age}")
print(f"Name of the youngest man: {youngest_man_name}")
print(f"Height of the youngest man: {youngest_man_height}")
print(f"Weight of the youngest man: {youngest_man_weight}")
print(f"Average height of women: {average_height_women}")
print(f"Median height of women: {median_height_women}")
print(f"Height of the tallest woman: {tallest_woman_height}")
print(f"Name of the tallest woman: {tallest_woman_name}")
print(f"Age of the tallest woman: {tallest_woman_age}")
print(f"Weight of the tallest woman: {tallest_woman_weight}")
print(f"Height of the shortest woman: {shortest_woman_height}")
print(f"Name of the shortest woman: {shortest_woman_name}")
print(f"Age of the shortest woman: {shortest_woman_age}")
print(f"Weight of the shortest woman: {shortest_woman_weight}")
