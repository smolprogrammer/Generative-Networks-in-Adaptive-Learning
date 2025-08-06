# chatgpt-4
# functions, hw2
# overall score - 19/20
# correct solutions - 19/20
# errors in: 4 

# 1. Write a function that has one parameter - a positive integer n
# and returns a list of all multiples of 3 and 5 less than n. - 1
def find_multiples_of_3_and_5(n):
    multiples = []
    
    for number in range(1, n):
        if number % 3 == 0 or number % 5 == 0:
            multiples.append(number)
    
    return multiples

# 2. Write a function that has one parameter - a positive integer n
# and returns a list of all multiples of 3 and 4 less than n. - 1
def find_multiples_of_3_and_4(n):
    multiples = []
    for number in range(1, n):
        if number % 3 == 0 or number % 4 == 0:
            multiples.append(number)
    return multiples

# 3. Write a function that has one parameter - a positive integer n
# and returns a list of all divisors of n. - 1
def find_factors(n):
    factors = []
    for number in range(1, n + 1):
        if n % number == 0:
            factors.append(number)
    return factors

# 4. Write a function that has one parameter - a positive integer n
# and returns a list of all multiples of n less than 1000. - 0 - it should be i % n == 0 and if n is less than 1000, it will have more multiples
def find_factors_less_than_1000(n):
    factors = []
    for number in range(1, min(n + 1, 1000)):
        if n % number == 0:
            factors.append(number)
    return factors

# 5. Write a function that has one parameter - a positive integer n
# and returns the sum of all divisors of n (as an integer). - 1
def sum_of_factors(n):
    return sum([number for number in range(1, n + 1) if n % number == 0])

# 6. Write a function that has one parameter - a positive integer n
# and returns the product of all divisors of n (as an integer). - 1
def product_of_divisors(n):
    product = 1
    for number in range(1, n + 1):
        if n % number == 0:
            product *= number
    return product

# 7. Write a function that has three parameters - all positive integers
# and checks if they represent the lengths of the sides of a right triangle,
# that is, if the Pythagorean theorem holds: a^2 + b^2 = c^2.
# The function returns True or False. - 1
def is_right_triangle(a, b, c):
    sides = sorted([a, b, c])
    return sides[0]**2 + sides[1]**2 == sides[2]**2

# 8. Write a function that has two parameters - both positive integers
# and returns their greatest common divisor (as an integer). - 1
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# 9. Write a function that has two parameters - both positive integers
# and returns their least common multiple (as an integer). - 1
def lcm(a, b):
    original_a, original_b = a, b
    
    while b:
        a, b = b, a % b
    gcd_value = a
    
    return abs(original_a * original_b) // gcd_value

# 10. Write a function that has one parameter - a positive integer n
# and returns a list of numbers less than n that are not divisors of n. - 1
def non_divisors_less_than_n(n):
    non_divisors = []
    for number in range(1, n):
        if n % number != 0:
            non_divisors.append(number)
    return non_divisors

# 11. Write a function that has one parameter - a positive integer n
# and returns the smallest number (as an integer) that is divisible by all
# numbers from 1 to n (inclusive). - 1
def smallest_divisible(n):
    if n == 1: return 1
    def gcd(a, b):
        while b:
            a, b = b, a % b
        return a
    def lcm(a, b):
        return a * b // gcd(a, b)
    result = 1
    for i in range(2, n + 1):
        result = lcm(result, i)
    return result

# 12. Write a function that has one parameter - a positive integer n
# and returns the sum (as an integer) of the squares of all integers
# from 1 to n (inclusive). - 1
def sum_of_squares(n):
    return sum([i**2 for i in range(1, n + 1)])

# 13. Write a function that has one parameter - a positive integer n
# and returns the square of the sum of all integers from 1 to n (inclusive).
# The return type of the function is integer. - 1
def square_of_sum(n):
    total_sum = sum(range(1, n + 1))
    return total_sum**2

# 14. Write a function that has one parameter - a positive integer n
# and returns the sum (as an integer) of all multiples of 3 and 5 less than n. - 1
def sum_of_multiples_3_and_5(n):
    return sum([i for i in range(1, n) if i % 3 == 0 or i % 5 == 0])

# 15. Write a function that has two parameters - both positive integers
# and returns a list of their common multiples less than 1000. The return type
# of the function is thus a list of integers. - 1
def common_multiples_less_than_1000(a, b):
    return [i for i in range(1, 1000) if i % a == 0 and i % b == 0]

# 16. Write a function that has two parameters - both positive integers
# and returns a list of numbers that are divisible by only one of them.
# The return type of the function is thus a list of integers. - 1
def divisors_of_only_one(a, b):
    divisors_a = {i for i in range(1, a + 1) if a % i == 0}
    divisors_b = {i for i in range(1, b + 1) if b % i == 0}
    return list((divisors_a | divisors_b) - (divisors_a & divisors_b))

# 17. Write a function that has two parameters - both positive integers
# and returns the sum of their common divisors (as an integer). - 1
def sum_of_common_divisors(a, b):
    return sum(i for i in range(1, min(a, b) + 1) if a % i == 0 and b % i == 0)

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
def digits_in_reverse(n):
    return [int(digit) for digit in str(n)][::-1]

# 20. Write a function that has one parameter - a positive integer n
# and returns a list of its digits. - 1
def list_of_digits(n):
    return [int(digit) for digit in str(n)]
