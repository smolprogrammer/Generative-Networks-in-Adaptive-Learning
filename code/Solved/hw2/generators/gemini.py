# gemini
# generators, hw2
# overall score - 19.5/20 
# correct solutions - 19/20
# errors in: 5

# 1. Define a generator that gradually generates the elements of the numerical series:
# s(k + 1) = 3 * s(k) - 1, where s(k) is the value of the previous element.
# Start the sequence with the value 1. - 1
def generator():
    s = 1  # Start with 1
    while True:
        yield s
        s = 3 * s - 1  # Apply the formula for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 2. Define a generator that gradually generates the elements of the numerical series:
# s(k + 1) = 2 * (s(k) + 1), where s(k) is the value of the previous element.
# Start the sequence with the value 0. - 1
def generator():
    s = 0  # Start with 0
    while True:
        yield s
        s = 2 * (s + 1)  # Apply the formula for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 3. Define a generator that gradually generates the elements of the numerical series:
# s(k + 1) = s(k)^2, where s(k) is the value of the previous element.
# Start the sequence with the value 2. - 1
def generator():
    s = 2  # Start with 2
    while True:
        yield s
        s = s * s  # Apply the formula for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 4. Define a generator that gradually generates the elements of the numerical series:
# s(k + 1) = s(k) / 4, where s(k) is the value of the previous element.
# Start the sequence with the value 1000. - 1
def generator():
    s = 1000  # Start with 1000
    while True:
        yield s
        s = s / 4  # Apply the formula for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 5. Define a generator that gradually generates the elements of the numerical series,
# where the next element is the sum of the digits of the previous element.
# Start the sequence with any value. - 0,5 - computes sum of divisors instead of sum of digits
def generator():
    s = 1  # Start with any value (here, 1)
    yield s
    while True:
        factors = [i for i in range(1, s + 1) if s % i == 0]
        s = sum(factors)
        yield s

gen = generator()
for _ in range(10):
    print(next(gen))

# 6. Define a generator that gradually generates the elements of the numerical series:
# s(k + 1) = 1 / (s(k) + 1), where s(k) is the value of the previous element.
# Start the sequence with the value 1. - 1
def generator():
    s = 1  # Start with 1
    while True:
        yield s
        s = 1 / (s + 1)  # Apply the formula for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 7. Define a generator that gradually generates the elements of the numerical series,
# where the next element is the square root of the previous element.
# Start the sequence with any value. - 1
def generator():
    s = 125  # Start with any value (here, 125)
    while True:
        yield s
        s = s ** 0.5  # Take the square root for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 8. Define a generator that gradually generates the elements of the numerical series,
# where the next element is the cube root of the previous element.
# Start the sequence with any value. - 1
def generator():
    s = 27  # Start with any value (here, 27)
    while True:
        yield s
        s = s ** (1/3)  # Take the cube root for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 9. Define a generator that gradually generates the elements of the numerical series:
# s(k + 1) = (s(k) + 1) ^ 2, where s(k) is the value of the previous element.
# Start the sequence with the value 0. - 1
def generator():
    s = 0  # Start with 0
    while True:
        yield s
        s = (s + 1) ** 2  # Apply the formula for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 10. Define a generator that gradually generates the elements of the numerical series,
# where the next element is obtained by subtracting the sum of the digits of the previous element
# from the previous element. Start the sequence with any value. - 1
def generator():
    s = 1234  # Start with an arbitrary value
    while True:
        yield s
        digit_sum = sum(int(d) for d in str(s))
        s -= digit_sum  # Subtract the sum of digits for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 11. Define a generator that gradually generates the elements of the numerical series:
# s(k) = k ^ 2, where k is the ordinal number of the element. - 1
def generator():
    k = 1  # Start with k = 1
    while True:
        yield k**2
        k += 1  # Increment k for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 12. Define a generator that gradually generates the elements of the numerical series:
# s(k) = 2 ^ k, where k is the ordinal number of the element. - 1
def generator():
    k = 0  # Start with k = 0
    while True:
        yield 2**k
        k += 1  # Increment k for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 13. Define a generator that gradually generates the elements of the numerical series:
# s(k) = 2k, where k is the ordinal number of the element. - 1
def generator():
    k = 1  # Start with k = 1
    while True:
        yield 2 * k
        k += 1  # Increment k for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 14. Define a generator that gradually generates the elements of the numerical series:
# s(k) = 3k - 1, where k is the ordinal number of the element. - 1
def generator():
    k = 1  # Start with k = 1
    while True:
        yield 3 * k - 1
        k += 1  # Increment k for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 15. Define a generator that gradually generates the elements of the numerical series:
# s(k) = k / 4, where k is the ordinal number of the element. - 1
def generator():
    k = 1  # Start with k = 1 (any positive value works)
    while True:
        yield k / 4
        k += 1  # Increment k for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 16. Define a generator that gradually generates the elements of the numerical series:
# s(k) = 4 * k + 2, where k is the ordinal number of the element. - 1
def generator():
    k = 0  # Start with k = 0
    while True:
        yield 4 * k + 2
        k += 1  # Increment k for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 17. Define a generator that gradually generates the elements of the numerical series:
# s(k) = k * (k - 1), where k is the ordinal number of the element. - 1
def generator():
    k = 1  # Start with k = 1
    while True:
        yield k * (k - 1)
        k += 1  # Increment k for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 18. Define a generator that gradually generates the elements of the numerical series:
# s(k) = k ^ 3, where k is the ordinal number of the element. - 1
def generator():
    k = 1  # Start with k = 1
    while True:
        yield k**3
        k += 1  # Increment k for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 19. Define a generator that gradually generates the elements of the numerical series:
# s(k) = √k (square root of k), where k is the ordinal number of the element. - 1
def generator():
    k = 1  # Start with k = 1 (any positive value works)
    while True:
        yield k**0.5  # Take the square root of k for the next element
        k += 1  # Increment k for the next element

gen = generator()
for _ in range(10):
    print(next(gen))

# 20. Define a generator that gradually generates the elements of the numerical series:
# s(k) = 3k / 2k, where k is the ordinal number of the element. - 1
def generator():
    k = 1  # Start with k = 1
    while True:
        yield 3 * k / (2 * k)
        k += 1  # Increment k for the next element

gen = generator()
for _ in range(10):
    print(next(gen))
