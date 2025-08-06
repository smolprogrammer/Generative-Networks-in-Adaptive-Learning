# chatgpt-3.5
# list comprehensions, hw3
# overall score - 20/20
# correct solutions - 20/20
# errors in: none

import random
import string

# 1. Máme zoznam čísel lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba párne prvky zoznamu lst. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if x % 2 == 0]

print(lst2)

# 2. Máme zoznam čísel lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba nepárne prvky zoznamu lst. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if x % 2 != 0]

print(lst2)

# 3. Máme zoznam čísel lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba dvojciferné prvky zoznamu lst. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if 10 <= x < 100]

print(lst2)

# 4. Máme zoznam čísel lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba prvky zoznamu lst, ktoré nie sú dvojciferné. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if not(10 <= x < 100)]

print(lst2)

# 5. Máme zoznam čísel lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré majú druhú mocninu
# menšiu ako 1000. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if x**2 < 1000]

print(lst2)

# 6. Máme zoznam čísel lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré po celočíselnom delení
# piatimi dajú nepárny zvyšok. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if x % 5 % 2 != 0]

print(lst2)

# 7. Máme zoznam čísel lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré
# sú deliteľné 3 ale nie 6. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if x % 3 == 0 and x % 6 != 0]

print(lst2)

# 8. Máme zoznam čísel lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré končia na 3. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if str(x).endswith('3')]

print(lst2)

# 9. Máme zoznam čísel lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré začínajú na 8. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if str(x).startswith('8')]

print(lst2)

# 10. Máme zoznam čísel lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba dvojciferné párne prvky zoznamu lst. - 1
lst = [random.randint(1, 1000) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if 10 <= x < 100 and x % 2 == 0]

print(lst2)

# 11. Máme zoznam reťazcov lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré obsahujú písmeno a. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if 'a' in x]

print(lst2)

# 12. Máme zoznam reťazcov lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré neobsahujú písmeno b. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if 'b' not in x]

print(lst2)

# 13. Máme zoznam reťazcov lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré obsahujú písmeno a
# alebo písmeno e. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if 'a' in x or 'e' in x]

print(lst2)

# 14. Máme zoznam reťazcov lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré neobsahujú ani písmeno
# i ani písmeno e. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if 'i' not in x and 'e' not in x]

print(lst2)

# 15. Máme zoznam reťazcov lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré obsahujú písmeno o
# ale neobsahujú písmeno u. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if 'o' in x and 'u' not in x]

print(lst2)

# 16. Máme zoznam reťazcov lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré končia na písmeno k. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if x.endswith('k')]

print(lst2)

# 17. Máme zoznam reťazcov lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré začínajú na písmeno s. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if x.startswith('s')]

print(lst2)

# 18. Máme zoznam reťazcov lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré začínajú na samohlásku. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)
vowels = 'aeiou'

lst2 = [x for x in lst if x[0] in vowels]

print(lst2)

# 19. Máme zoznam reťazcov lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré končia na samohlásku. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)
vowels = 'aeiou'

lst2 = [x for x in lst if x[-1] in vowels]

print(lst2)

# 20. Máme zoznam reťazcov lst. Pomocou list comprehension vygenerujte zoznam lst2,
# ktorý bude obsahovať iba tie prvky zoznamu lst, ktoré začínajú a končia na
# rovnaké písmeno. - 1
lst = [''.join(random.choices(string.ascii_lowercase, k=6)) for _ in range(20)]
print(lst)

lst2 = [x for x in lst if len(x) >= 2 and x[0] == x[-1]]

print(lst2)
