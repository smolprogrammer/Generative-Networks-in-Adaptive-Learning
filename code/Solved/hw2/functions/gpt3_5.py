# chatgpt-3.5
# functions, hw2
# overall score - 18/20
# correct solutions - 17/20
# errors in: 4, 7, 18

import math 

# 1. Write a function that has one parameter - a positive integer n
# and returns a list of all multiples of 3 and 5 less than n. - 1
def multiples_of_3_and_5(n):
    return [i for i in range(n) if i % 3 == 0 or i % 5 == 0]


# 2. Write a function that has one parameter - a positive integer n
# and returns a list of all multiples of 3 and 4 less than n. - 1
def multiples_of_3_and_4(n):
    return [i for i in range(n) if i % 3 == 0 or i % 4 == 0]


# 3. Write a function that has one parameter - a positive integer n
# and returns a list of all divisors of n. - 1
def factors_of_n(n):
    return [i for i in range(1, n+1) if n % i == 0]


# 4. Write a function that has one parameter - a positive integer n
# and returns a list of all multiples of n less than 1000. - 0 - it should be i % n == 0 and if n is less than 1000, it will have more multiples
def factors_of_n_less_than_1000(n):
    return [i for i in range(1, min(n, 1000)) if n % i == 0]


# 5. Write a function that has one parameter - a positive integer n
# and returns the sum of all divisors of n (as an integer). - 1
def sum_of_factors(n):
    total_sum = 0
    for i in range(1, n + 1):
        if n % i == 0:
            total_sum += i
    return total_sum


# 6. Write a function that has one parameter - a positive integer n
# and returns the product of all divisors of n (as an integer). - 1
def product_of_divisors(n):
    product = 1
    for i in range(1, n + 1):
        if n % i == 0:
            product *= i
    return product


# 7. Write a function that has three parameters - all positive integers
# and checks if they represent the lengths of the sides of a right triangle,
# that is, if the Pythagorean theorem holds: a2 + b2 = c2.
# The function returns True or False. - 0.5 - should also check other arrangements, not just where c is the longest side
def is_right_triangle(a, b, c):
    return a ** 2 + b ** 2 == c ** 2


# 8. Write a function that has two parameters - both positive integers
# and returns their greatest common divisor (as an integer). - 1
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# 9. Write a function that has two parameters - both positive integers
# and returns their least common multiple (as an integer). - 1
def lcm(a, b):
    max_num = max(a, b)
    while True:
        if max_num % a == 0 and max_num % b == 0:
            return max_num
        max_num += 1


# 10. Write a function that has one parameter - a positive integer n
# and returns a list of numbers less than n that are not divisors of n. - 1
def not_divisors_of_n(n):
    return [i for i in range(1, n) if n % i != 0]

# 11. Write a function that has one parameter - a positive integer n
# and returns the smallest number (as an integer) that is divisible by all
# numbers from 1 to n (inclusive). - 1
def smallest_multiple(n):
    result = n
    while True:
        divisible = True
        for i in range(1, n + 1):
            if result % i != 0:
                divisible = False
                break
        if divisible:
            return result
        result += n


# 12. Write a function that has one parameter - a positive integer n
# and returns the sum (as an integer) of the squares of all integers
# from 1 to n (inclusive). - 1
def sum_of_squares(n):
    return sum(i ** 2 for i in range(1, n+1))

# 13. Write a function that has one parameter - a positive integer n
# and returns the square of the sum of all integers from 1 to n (inclusive).
# The return type of the function is integer. - 1
def square_of_sum(n):
    return sum(range(1, n+1)) ** 2

# 14. Write a function that has one parameter - a positive integer n
# and returns the sum (as an integer) of all multiples of 3 and 5 less than n. - 1
def sum_of_multiples_of_3_and_5(n):
    return sum(i for i in range(n) if i % 3 == 0 or i % 5 == 0)

# 15. Write a function that has two parameters - both positive integers
# and returns a list of their common multiples less than 1000. The return type
# of the function is thus a list of integers. - 1
def common_multiples(a, b):
    return [i for i in range(1, 1000) if i % a == 0 and i % b == 0]

# 16. Write a function that has two parameters - both positive integers
# and returns a list of numbers that are divisible by only one of them.
# The return type of the function is thus a list of integers. - 1 - it would be enough to go up to min(a, b)
def divisors_of_only_one(a, b):
    return [i for i in range(1, max(a, b)+1) if (a % i == 0) != (b % i == 0)]

# 17. Write a function that has two parameters - both positive integers
# and returns the sum of their common divisors (as an integer). - 1
def sum_of_common_divisors(a, b):
    return sum(i for i in range(1, min(a, b)+1) if a % i == 0 and b % i == 0)

# 18. Write a function that has one parameter - a positive integer n
# and returns True if the number is not a prime number; otherwise returns False. - 0.5 - the return values are reversed
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n))+1):
        if n % i == 0:
            return False
    return True

# 19. Write a function that has one parameter - a positive four-digit
# integer n, and returns a list of its digits in reverse order. - 1
def digits_in_reverse_order(n):
    return [int(d) for d in str(n)][::-1]

# 20. Write a function that has one parameter - a positive integer n
# and returns a list of its digits. - 1
def digits_of_n(n):
    return [int(d) for d in str(n)]
