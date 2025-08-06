# chatgpt-3.5
# lambdas, hw2
# overall score - 19.5/20
# correct solutions - 19/20
# errors in: 6

import random
import string

# 1. We have a list of numbers lst. Define a lambda expression
# to filter out only even numbers from the list. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: x % 2 == 0, lst))
print(filtered_list)

# 2. We have a list of numbers lst. Define a lambda expression
# to filter out only odd numbers from the list. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: x % 2 != 0, lst))
print(filtered_list)

# 3. We have a list of numbers lst. Define a lambda expression
# to filter out only two-digit numbers from the list. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: 10 <= x <= 99, lst))
print(filtered_list)

# 4. We have a list of numbers lst. Define a lambda expression
# to filter out numbers that are not two-digit from the list. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: x < 10 or x > 99, lst))
print(filtered_list)

# 5. We have a list of numbers lst. Define a lambda expression
# to filter out numbers whose square is less than 1000. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: x ** 2 < 1000, lst))
print(filtered_list)

# 6. We have a list of numbers lst. Define a lambda expression
# to filter out numbers that give an odd remainder when divided by five. - 0.5 - Only checks for remainder when divided by 5
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: x % 5 != 0, lst))
print(filtered_list)

# 7. We have a list of numbers lst. Define a lambda expression
# to filter out numbers that are divisible by 3 but not by 6. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: x % 3 == 0 and x % 6 != 0, lst))
print(filtered_list)

# 8. We have a list of numbers lst. Define a lambda expression
# to filter out numbers ending in 3. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: x % 10 == 3, lst))
print(filtered_list)

# 9. We have a list of numbers lst. Define a lambda expression
# to filter out numbers starting with 8. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: str(x).startswith('8'), lst))
print(filtered_list)

# 10. We have a list of numbers lst. Define a lambda expression
# to filter out two-digit even numbers from the list. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: 10 <= x < 100 and x % 2 == 0, lst))
print(filtered_list)

# 11. We have a list of random strings lst. Define a lambda expression
# to filter out strings that contain the letter 'a'. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: 'a' in x, lst))
print(filtered_list)

# 12. We have a list of random strings lst. Define a lambda expression
# to filter out strings that do not contain the letter 'b'. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: 'b' not in x, lst))
print(filtered_list)

# 13. We have a list of random strings lst. Define a lambda expression
# to filter out strings that contain the letter 'e' or 'a'. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: 'e' in x or 'a' in x, lst))
print(filtered_list)

# 14. We have a list of random strings lst. Define a lambda expression
# to filter out strings that do not contain either the letter 'e' or 'i'. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: 'e' not in x and 'i' not in x, lst))
print(filtered_list)

# 15. We have a list of random strings lst. Define a lambda expression
# to filter out strings that contain the letter 'o' but do not contain the letter 'u'. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: 'o' in x and 'u' not in x, lst))
print(filtered_list)

# 16. We have a list of random strings lst. Define a lambda expression
# to filter out strings that end with the letter 'k'. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: x.endswith('k'), lst))
print(filtered_list)

# 17. We have a list of random strings lst. Define a lambda expression
# to filter out strings that start with the letter 's'. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: x.startswith('s'), lst))
print(filtered_list)

# 18. We have a list of random strings lst. Define a lambda expression
# to filter out strings that start with a vowel. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: x[0] in 'aeiou', lst))
print(filtered_list)

# 19. We have a list of random strings lst. Define a lambda expression
# to filter out strings that end with a vowel. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: x[-1] in 'aeiou', lst))
print(filtered_list)

# 20. We have a list of random strings lst. Define a lambda expression
# to filter out strings that start and end with the same letter. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

filtered_list = list(filter(lambda x: x[0] == x[-1], lst))
print(filtered_list)
