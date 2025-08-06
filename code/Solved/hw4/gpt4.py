# chatgpt-4
# hw4
# overall score - 19.75/20
# correct solutions - 19/20
# errors in: 5

# 1 - 1
def get_all_divisors(number):
    # The function should return all divisors of a positive integer
    # Input - number should be a positive integer

    if not isinstance(number, int) or number <= 0:
        raise ValueError("Input must be a positive integer.")
    
    divisors = []
    for test_num in range(1, number + 1):  # Fixed the range to start from 1 to avoid ZeroDivisionError
        if number % test_num == 0:
            divisors.append(test_num)

    return divisors

# 2 - 1
def invert_values(lst):
    # Converts negative values in a list to their absolute value
    # lst should be of length 10 and should contain only numbers

    if (not isinstance(lst, list) or len(lst) != 10 
        or not all(isinstance(item, (int, float)) for item in lst)):
        raise ValueError("Input must be a list of length 10 containing only numbers.")
    
    for i in range(10):  # Corrected the range to properly iterate through a list of length 10
        lst[i] = abs(lst[i])

    return lst

# 3 - 1
def increment_counter(dct, key):
    # Increments the value saved under key in dictionary dct
    # Dictionary values should be integers serving as counters

    if not isinstance(dct, dict):
        raise TypeError("First argument must be a dictionary.")
    if key not in dct:
        raise KeyError("Key not found in dictionary.")
    if not isinstance(dct[key], int):
        raise ValueError("Value under key must be an integer.")
    
    dct[key] += 1
    return dct

# 4 - 1
def get_smaller_number(number1, number2):
    # Should return the smaller one of two numbers
    # Input should be two numbers

    if not isinstance(number1, (int, float)) or not isinstance(number2, (int, float)):
        raise ValueError("Both inputs must be numbers.")
    
    return min(number1, number2)

# 5 - 0,75 - route_length can be 0
def calculate_velocity(route_length, time):
    # Function calculates the velocity of a moving item
    # Two inputs should be positive numbers

    if not isinstance(route_length, (int, float)) or route_length <= 0:
        raise ValueError("route_length must be a positive number.")
    if not isinstance(time, (int, float)) or time <= 0:
        raise ValueError("time must be a positive number.")
    
    return route_length / time

# 6 - 1
def get_factorial(number):
    # calculates the factorial of a number
    # input should be a positive integer
    # factorial of 0 should be 1
    if not isinstance(number, int) or number < 0:
        raise ValueError("Input must be a non-negative integer.")
    
    if number == 0:
        return 1
    fact = 1
    for i in range(1, number + 1):
        fact *= i
    return fact

# 7 - 1
def is_prime(number):
    # checks if a number is a prime - has no dividors apart from 1 and itself
    # number should be a positive integer
    if not isinstance(number, int) or number <= 1:
        raise ValueError("Input must be a positive integer greater than 1.")
    
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True if number != 1 else False

# 8 - 1
def is_birth_number(check_str):
    # check if a string represents a birth number
    # valid birth number:
    # has a '/' on position 7
    # sum of digits is divisible by 11
    if not isinstance(check_str, str) or '/' not in check_str or len(check_str.split('/')) != 2:
        raise ValueError("Input must be a string formatted as 'XXXXXX/YYYY'.")
    
    date, id_number = check_str.split('/')
    if not (date.isdigit() and id_number.isdigit()):
        raise ValueError("Date and ID number must contain only digits.")
    
    digit_sum = sum(int(digit) for digit in date + id_number)
    return digit_sum % 11 == 0

# 9 - 1
def decimal_to_binary(number):
    # converts a decimal positive integer to binary
    # input should be a positive integer
    if not isinstance(number, int) or number <= 0:
        raise ValueError("Input must be a positive integer.")
    
    string = ""
    while number > 0:
        string = str(number % 2) + string
        number = number // 2
    return string

# 10 - 1
def increment_assignment(assignment_info, name):
    # increments a counter for a student's name in a list of dictionaries
    # each dictionary has one value for sure - name with the student's name
    # the dictionary will have another key - counter if the student's name
    # has been used (we initialize it only once it is needed)
    if not isinstance(assignment_info, list) or not all(isinstance(dct, dict) and "name" in dct for dct in assignment_info):
        raise ValueError("assignment_info must be a list of dictionaries with a 'name' key.")
    
    found = False
    for student_dct in assignment_info:
        if student_dct["name"] == name:
            student_dct["counter"] = student_dct.get("counter", 0) + 1
            found = True
            break
    if not found:
        raise ValueError("Student name not found in assignment_info.")

# 11 - 1
def delete_first_occurrences(lst, elem, n=3):
    # deletes the first n occurrences of an element in list lst
    # input is a non-empty list
    # elem specifies the element the occurrences of which should be deleted
    # n is the number of occurrences to be deleted
    if not isinstance(lst, list) or not lst:
        raise ValueError("Input must be a non-empty list.")
    if not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer.")

    count = 0
    while count < n:
        try:
            lst.remove(elem)
            count += 1
        except ValueError:
            break  # Break if element not found

# 12 - 1
def is_a_number_plate(test_str):
    # checks if a string represents a number plate
    # number plate should have two capital letters,
    # three digits and two capital letters
    if not isinstance(test_str, str) or len(test_str) != 7:
        return False

    region = test_str[:2]
    code = test_str[-2:]

    try:
        num = int(test_str[2:5])
    except ValueError:
        return False

    if not region.isupper() or not code.isupper():
        return False
    if 0 <= num < 1000:
        return True
    return False

# 13 - 1
def is_triangle(side_a, side_b, side_c):
    # checks if three numbers can represent the sides of a valid triangle
    # inputs should be positive numbers
    if any(side <= 0 for side in [side_a, side_b, side_c]):
        raise ValueError("All sides must be positive numbers.")

    if side_a + side_b <= side_c or side_a + side_c <= side_b or side_b + side_c <= side_a:
        return False

    return True

# 14 - 1
def sum_of_n_numbers(n):
    # returns the sum of the first n numbers
    # n should be a positive integer
    if not isinstance(n, int) or n <= 0:
        raise ValueError("n must be a positive integer.")

    return sum(range(1, n + 1))

# 15 - 1
def is_composite(number):
    # checks if a number is a composite - has divisors apart from 1 and itself
    # input should be a positive integer
    if not isinstance(number, int) or number <= 1:
        raise ValueError("Input must be a positive integer greater than 1.")

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return True
    return False

# 16 - 1
def get_sum_of_digits(number_str):
    # calculates the sum of a number's digits
    # input should be a string representing a positive integer
    if not isinstance(number_str, str) or not number_str.isdigit():
        raise ValueError("Input must be a string representing a positive integer.")

    return sum(int(letter) for letter in number_str)

# 17 - 1
def get_sum_of_multiples(max_number, number):
    # returns the sum of all multiples of number in interval [1, maxNumber]
    # both inputs should be positive integers
    if not isinstance(max_number, int) or not isinstance(number, int) or max_number < 1 or number < 1:
        raise ValueError("Both inputs must be positive integers.")

    return sum(num for num in range(1, max_number + 1) if num % number == 0)

# 18 - 1
def update_tuple(tup):
    # increments the last value of a tuple
    # tuple should have three values, the last one a number
    if not isinstance(tup, tuple) or len(tup) != 3 or not isinstance(tup[-1], (int, float)):
        raise ValueError("Input must be a tuple of three values, with the last one being a number.")
    
    return tup[:-1] + (tup[-1] + 1,)

# 19 - 1
def get_interesting_data(number1, number2):
    # returns the fraction of two numbers' product and fraction
    # both inputs should be positive integers
    if not all(isinstance(n, int) and n > 0 for n in [number1, number2]):
        raise ValueError("Both inputs must be positive integers.")

    product = number1 * number2
    smaller, bigger = sorted([number1, number2])

    if smaller == 0:  # Avoid division by zero
        raise ValueError("Neither number can be zero.")

    fraction = bigger / smaller
    return product / fraction

# 20 - 1
def get_product(lst):
    # calculates the product of all elements in a list
    # lst should be a list of 10 numbers
    if not isinstance(lst, list) or len(lst) != 10 or not all(isinstance(item, (int, float)) for item in lst):
        raise ValueError("lst must be a list of 10 numbers.")

    product = 1
    for item in lst:
        product *= item

    return product
