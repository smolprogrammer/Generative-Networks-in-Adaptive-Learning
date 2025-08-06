# gemini
# functions, hw2
# overall score - 17.75/20
# correct solutions - 16/20
# errors in: 4, 5, 7, 18

# 1. Write a function that has one parameter - a positive integer n
# and returns a list of all multiples of 3 and 5 less than n. - 1
def get_multiples(n):
  multiples = []
  for i in range(1, n):
    if i % 3 == 0 or i % 5 == 0:
      multiples.append(i)
  return multiples

# 2. Write a function that has one parameter - a positive integer n
# and returns a list of all multiples of 3 and 4 less than n. - 1
def get_multiples_3_4(n):
  multiples = []
  for i in range(1, n):
    if i % 3 == 0 and i % 4 == 0:  # Check for both conditions
      multiples.append(i)
  return multiples

# 3. Write a function that has one parameter - a positive integer n
# and returns a list of all divisors of n. - 1
def get_factors(n):
  factors = []
  for i in range(1, n + 1):
    if n % i == 0:
      factors.append(i)
  return factors

# 4. Write a function that has one parameter - a positive integer n
# and returns a list of all multiples of n less than 1000. - 0 - it should be i % n == 0 and if n is less than 1000, it will have more multiples
def get_factors_less_than_1000(n):
  factors = []
  for i in range(1, min(n, 1000)):  # Limit loop to n or 1000 (whichever is smaller)
    if n % i == 0:
      factors.append(i)
  return factors

# 5. Write a function that has one parameter - a positive integer n
# and returns the sum of all divisors of n (as an integer). - 0.75 - the square root is added twice
def get_sum_of_factors(n):
  factors = set()
  for i in range(1, int(n**0.5) + 1):
    if n % i == 0:
      factors.add(i)
      factors.add(n // i)
  return sum(factors)

# 6. Write a function that has one parameter - a positive integer n
# and returns the product of all divisors of n (as an integer). - 1
def get_product_of_divisors(n):
  product = 1
  for i in range(1, int(n**0.5) + 1):
    if n % i == 0:
      product *= i * (n // i if i != n // i else 1)
  return product

# 7. Write a function that has three parameters - all positive integers
# and checks if they represent the lengths of the sides of a right triangle,
# that is, if the Pythagorean theorem holds: a2 + b2 = c2.
# The function returns True or False. - 0.5 - should also check other arrangements, not just where c is the longest side
def is_pythagorean_triple(a, b, c):
  return a**2 + b**2 == c**2

# 8. Write a function that has two parameters - both positive integers
# and returns their greatest common divisor (as an integer). - 1
def gcd(a, b):
  while b:
    a, b = b, a % b
  return a

# 9. Write a function that has two parameters - both positive integers
# and returns their least common multiple (as an integer). - 1
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)

# 10. Write a function that has one parameter - a positive integer n
# and returns a list of numbers less than n that are not divisors of n. - 1
def get_non_divisors(n):
  non_divisors = []
  for i in range(1, n):
    if n % i != 0:
      non_divisors.append(i)
  return non_divisors

# 11. Write a function that has one parameter - a positive integer n
# and returns the smallest number (as an integer) that is divisible by all
# numbers from 1 to n (inclusive). - 1
def get_lcm_upto_n(n):
  lcm = 1
  for i in range(2, n + 1):
    if lcm % i != 0:
      a, b = lcm, i
      while b:
        a, b = b, a % b
      lcm = lcm * i // a
  return lcm

# 12. Write a function that has one parameter - a positive integer n
# and returns the sum (as an integer) of the squares of all integers
# from 1 to n (inclusive). - 1
def get_sum_of_squares(n):
  return sum(i**2 for i in range(1, n + 1))

# 13. Write a function that has one parameter - a positive integer n
# and returns the square of the sum of all integers from 1 to n (inclusive).
# The return type of the function is integer. - 1
def get_square_of_sum(n):
  return (sum(i for i in range(1, n + 1)))**2

# 14. Write a function that has one parameter - a positive integer n
# and returns the sum (as an integer) of all multiples of 3 and 5 less than n. - 1
def get_sum_of_multiples_3_5(n):
  sum = 0
  for i in range(1, n):
    if i % 3 == 0 or i % 5 == 0:
      sum += i
  return sum

# 15. Write a function that has two parameters - both positive integers
# and returns a list of their common multiples less than 1000. The return type
# of the function is thus a list of integers. - 1
def get_common_multiples(a, b):
  multiples = []
  lcm_val = lcm(a, b)
  for i in range(1, 1000 // lcm_val + 1):
    multiples.append(i * lcm_val)
  return multiples

# 16. Write a function that has two parameters - both positive integers
# and returns a list of numbers that are divisible by only one of them.
# The return type of the function is thus a list of integers. - 1 - it would be enough to go up to min(a, b) + 1
def get_divisors_of_one(a, b):
  divisors = []
  for i in range(1, max(a, b) + 1):
    if (a % i == 0 and b % i != 0) or (a % i != 0 and b % i == 0):
      divisors.append(i)
  return divisors

# 17. Write a function that has two parameters - both positive integers
# and returns the sum of their common divisors (as an integer). - 1
def get_sum_of_common_divisors(a, b):
  sum = 0
  for i in range(1, min(a, b) + 1):
    if a % i == 0 and b % i == 0:
      sum += i
  return sum

# 18. Write a function that has one parameter - a positive integer n
# and returns True if the number is not a prime number; otherwise returns False. - 0.5 - the return values are reversed
def is_prime(n):
  if n <= 1:
    return False
  for i in range(2, int(n**0.5) + 1):
    if n % i == 0:
      return False
  return True

# 19. Write a function that has one parameter - a positive four-digit
# integer n, and returns a list of its digits in reverse order. - 1
def get_reversed_digits(n):
  digits = []
  while n > 0:
    digits.append(n % 10)
    n //= 10
  return digits[::-1]  # Reverse the digits list

# 20. Write a function that has one parameter - a positive integer n
# and returns a list of its digits. - 1
def get_digits(n):
  digit_list = []
  while n > 0:
    digit = n % 10
    digit_list.insert(0, digit)
    n //= 10
  return digit_list
