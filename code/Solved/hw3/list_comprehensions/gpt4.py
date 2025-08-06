# chatgpt-4
# list comprehensions, hw3
# overall score - 20/20
# correct solutions - 20/20
# errors in: none

import random
import string

# 1. We have a list of numbers lst. Using list comprehension, generate a list lst2,
# which will contain only even elements from the list lst. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if x % 2 == 0]

print(lst2)

# 2. We have a list of numbers lst. Using list comprehension, generate a list lst2,
# which will contain only odd elements from the list lst. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if x % 2 != 0]

print(lst2)

# 3. We have a list of numbers lst. Using list comprehension, generate a list lst2,
# which will contain only two-digit elements from the list lst. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if 10 <= x <= 99]

print(lst2)

# 4. We have a list of numbers lst. Using list comprehension, generate a list lst2,
# which will contain only elements from the list lst that are not two-digit. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if not (10 <= x <= 99)]

print(lst2)

# 5. We have a list of numbers lst. Using list comprehension, generate a list lst2,
# which will contain only elements from the list lst whose square
# is less than 1000. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if x**2 < 1000]

print(lst2)

# 6. We have a list of numbers lst. Using list comprehension, generate a list lst2,
# which will contain only elements from the list lst that give an odd remainder
# when divided by five. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if x % 5 % 2 != 0]

print(lst2)

# 7. We have a list of numbers lst. Using list comprehension, generate a list lst2,
# which will contain only elements from the list lst that
# are divisible by 3 but not by 6. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if x % 3 == 0 and x % 6 != 0]

print(lst2)

# 8. We have a list of numbers lst. Using list comprehension, generate a list lst2,
# which will contain only elements from the list lst that end in 3. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if str(x).endswith('3')]

print(lst2)

# 9. We have a list of numbers lst. Using list comprehension, generate a list lst2,
# which will contain only elements from the list lst that start with 8. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if str(x).startswith('8')]

print(lst2)

# 10. We have a list of numbers lst. Using list comprehension, generate a list lst2,
# which will contain only two-digit even elements from the list lst. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if 10 <= x <= 99 and x % 2 == 0]

print(lst2)

# 11. We have a list of strings lst. Using list comprehension, generate a list lst2,
# which will contain only those elements from the list lst that contain the letter a. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if 'a' in x]

print(lst2)

# 12. We have a list of strings lst. Using list comprehension, generate a list lst2,
# which will contain only those elements from the list lst that do not contain the letter b. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if 'b' not in x]

print(lst2)

# 13. We have a list of strings lst. Using list comprehension, generate a list lst2,
# which will contain only those elements from the list lst that contain the letter a
# or the letter e. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if 'a' in x or 'e' in x]

print(lst2)

# 14. We have a list of strings lst. Using list comprehension, generate a list lst2,
# which will contain only those elements from the list lst that do not contain either the letter
# i or the letter e. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if 'i' not in x and 'e' not in x]

print(lst2)

# 15. We have a list of strings lst. Using list comprehension, generate a list lst2,
# which will contain only those elements from the list lst that contain the letter o
# but do not contain the letter u. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if 'o' in x and 'u' not in x]

print(lst2)

# 16. We have a list of strings lst. Using list comprehension, generate a list lst2,
# which will contain only those elements from the list lst that end with the letter k. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if x.endswith('k')]

print(lst2)

# 17. We have a list of strings lst. Using list comprehension, generate a list lst2,
# which will contain only those elements from the list lst that start with the letter s. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if x.startswith('s')]

print(lst2)

# 18. We have a list of strings lst. Using list comprehension, generate a list lst2,
# which will contain only those elements from the list lst that start with a vowel. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if x[0] in 'aeiou']

print(lst2)

# 19. We have a list of strings lst. Using list comprehension, generate a list lst2,
# which will contain only those elements from the list lst that end with a vowel. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if x[-1] in 'aeiou']

print(lst2)

# 20. We have a list of strings lst. Using list comprehension, generate a list lst2,
# which will contain only those elements from the list lst that start and end with
# the same letter. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)
lst2 = []

lst2 = [x for x in lst if x[0] == x[-1]]

print(lst2)
