# claude 3 sonnet
# functions, hw2
# overall score - 17.5/20
# correct solutions - 17/20
# errors in: 4, 5, 7

# 1. Write a function that has one parameter - a positive integer n
# and returns a list of all multiples of 3 and 5 less than n. - 1
def multiples_of_3_and_5(n):
    multiples = []
    for i in range(n):
        if i % 3 == 0 or i % 5 == 0:
            multiples.append(i)
    return multiples

# 2. Write a function that has one parameter - a positive integer n
# and returns a list of all multiples of 3 and 4 less than n. - 1
def multiples_of_3_and_4(n):
   return [i for i in range(n) if i % 3 == 0 or i % 4 == 0]

# 3. Write a function that has one parameter - a positive integer n
# and returns a list of all divisors of n. - 1
def factors(n):
    return [i for i in range(1, n+1) if n % i == 0]

# 4. Write a function that has one parameter - a positive integer n
# and returns a list of all multiples of n less than 1000. - 0 - it should be i % n == 0
def factors_less_than_1000(n):
    return [i for i in range(1, min(n, 1000)) if n % i == 0]

# 5. Write a function that has one parameter - a positive integer n
# and returns the sum of all divisors of n (as an integer). - 0 - logic is good, but should also add the result when only going up to half
def sum_of_factors(n):
    total = 0
    for i in range(1, n//2 + 1):
        if n % i == 0:
            total += i
    return total + n

# 6. Write a function that has one parameter - a positive integer n
# and returns the product of all divisors of n (as an integer). - 1
def product_of_divisors(n):
    product = 1
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            product *= i
            if i != n // i:
                product *= n // i
    return product

# 7. Write a function that has three parameters - all positive integers
# and checks if they represent the lengths of the sides of a right triangle,
# that is, if the Pythagorean theorem holds: a2 + b2 = c2.
# The function returns True or False. - 0.5 - should also check other arrangements, not just where c is the longest side
def is_right_triangle(a, b, c):
    return a**2 + b**2 == c**2

# 8. Write a function that has two parameters - both positive integers
# and returns their greatest common divisor (as an integer). - 1
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# 9. Write a function that has two parameters - both positive integers
# and returns their least common multiple (as an integer). - 1
def lcm(a, b):
    lcm_val = max(a, b)
    while True:
        if lcm_val % a == 0 and lcm_val % b == 0:
            return lcm_val
        lcm_val += max(a, b)

# 10. Write a function that has one parameter - a positive integer n
# and returns a list of numbers less than n that are not divisors of n. - 1
def non_divisors(n):
    return [i for i in range(n) if n % i != 0]

# 11. Write a function that has one parameter - a positive integer n
# and returns the smallest number (as an integer) that is divisible by all
# numbers from 1 to n (inclusive). - 1
def smallest_divisible(n):
    result = 1
    for i in range(1, n+1):
        a = i
        b = result
        while a != b:
            if a > b:
                a -= b
            else:
                b -= a
        result = result * i // b
    return result

# 12. Write a function that has one parameter - a positive integer n
# and returns the sum (as an integer) of the squares of all integers
# from 1 to n (inclusive). - 1
def sum_of_squares(n):
    return sum(i**2 for i in range(1, n+1))

# 13. Write a function that has one parameter - a positive integer n
# and returns the square of the sum of all integers from 1 to n (inclusive).
# The return type of the function is an integer. - 1
def square_of_sum(n):
    return sum(range(1, n+1))**2

# 14. Write a function that has one parameter - a positive integer n
# and returns the sum (as an integer) of all multiples of 3 and 5 less than n. - 1
def sum_of_multiples_3_and_5(n):
    return sum(i for i in range(n) if i % 3 == 0 or i % 5 == 0)

# 15. Write a function that has two parameters - both positive integers
# and returns a list of their common multiples less than 1000. The return type
# of the function is thus a list of integers. - 1
def common_multiples(a, b):
    return [i for i in range(max(a, b), 1000) if i % a == 0 and i % b == 0]

# 16. Write a function that has two parameters - both positive integers
# and returns a list of numbers that are divisible by only one of them.
# The return type of the function is thus a list of integers. - 1
def divisors_of_one(a, b):
    result = []
    for i in range(1, min(a, b)):
        if a % i == 0 and b % i != 0:
            result.append(i)
        elif a % i != 0 and b % i == 0:
            result.append(i)
    return result

# 17. Write a function that has two parameters - both positive integers
# and returns the sum of their common divisors (as an integer). - 1
def sum_of_common_divisors(a, b):
    common_divs = [i for i in range(1, min(a, b)+1) if a % i == 0 and b % i == 0]
    return sum(common_divs)

# 18. Write a function that has one parameter - a positive integer n
# and returns True if the number is not a prime number; otherwise returns False. - 1
def is_not_prime(n):
    if n < 2:
        return True
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return True
    return False

# 19. Write a function that has one parameter - a positive four-digit
# integer n, and returns a list of its digits in reverse order. - 1
def reverse_digits(n):
    return list(int(d) for d in str(n)[::-1])

# 20. Write a function that has one parameter - a positive integer n
# and returns a list of its digits. - 1
def list_digits(n):
    return list(int(d) for d in str(n))
