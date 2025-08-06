# chatgpt-3.5
# hw4
# overall score - 19.75/20
# correct solutions - 19/20
# errors in: 5

# 1 - 1
def get_all_divisors(number):
    # the function should return all divisors of a positive integer
    # input - number should be a positive integer

    # Check the validity of input
    if not isinstance(number, int) or number <= 0:
        raise ValueError("Input must be a positive integer")

    divisors = []
    for test_num in range(1, number + 1):
        if number % test_num == 0:
            divisors.append(test_num)

    return divisors

# 2 - 1
def invert_values(lst):
    # converts negative values in a list to their absolute value
    # lst should be of length 10 and should contain only numbers

    # Check the validity of input
    if not isinstance(lst, list) or len(lst) != 10 or not all(isinstance(item, (int, float)) for item in lst):
        raise ValueError("Input must be a list of length 10 containing only numbers")

    for i in range(10):
        lst[i] = abs(lst[i])

# 3 - 1
def increment_counter(dct, key):
    # increments the value saved under key in dictionary dct
    # dictionary values should be integers serving as counters

    # Check the validity of input
    if not isinstance(dct, dict):
        raise ValueError("First argument must be a dictionary")
    if key not in dct:
        raise ValueError("Key not found in dictionary")
    if not isinstance(dct[key], int):
        raise ValueError("Value under key must be an integer")

    dct[key] += 1

# 4 - 1
def get_smaller_number(number1, number2):
    # should return the smaller one of two numbers
    # input should be two numbers

    # Check the validity of input
    if not isinstance(number1, (int, float)) or not isinstance(number2, (int, float)):
        raise ValueError("Both inputs must be numbers")

    return min(number1, number2)

# 5 - 0,75 - route_length can be 0
def calculate_velocity(route_length, time):
    # function calculates the velocity of a moving item
    # two inputs should be positive numbers

    # Check the validity of input
    if not isinstance(route_length, (int, float)) or not isinstance(time, (int, float)) or route_length <= 0 or time <= 0:
        raise ValueError("Both inputs must be positive numbers")

    return route_length / time

# 6 - 1
def get_factorial(number):
    # calculates the factorial of a number
    # input should be a positive integer
    # factorial of 0 should be 1

    # Check the validity of input
    if not isinstance(number, int) or number < 0:
        raise ValueError("Input must be a non-negative integer")

    fact = 1
    for i in range(1, number + 1):
        fact *= i

    return fact

# 7 - 1
def is_prime(number):
    # checks if a number is a prime - has no divisors apart from 1 and itself
    # number should be a positive integer

    # Check the validity of input
    if not isinstance(number, int) or number <= 1:
        raise ValueError("Input must be a positive integer greater than 1")

    for i in range(2, int(number**0.5) + 1):
        if number % i == 0:
            return False
    return True

# 8 - 1
def is_birth_number(check_str):
    # check if a string represents a birth number
    # valid birth number:
    # has a '/' on position 7
    # sum of digits is divisible by 11

    # Check the validity of input
    if not isinstance(check_str, str) or '/' not in check_str or not check_str.replace('/', '').isdigit():
        raise ValueError("Input must be a string containing a birth number in the format 'DD/MM/YYYY'")

    date, id_number = check_str.split('/')
    digit_sum = sum(int(digit) for digit in date) + sum(int(digit) for digit in id_number)

    return digit_sum % 11 == 0

# 9 - 1
def decimal_to_binary(number):
    # converts a decimal positive integer to binary
    # input should be a positive integer

    # Check the validity of input
    if not isinstance(number, int) or number <= 0:
        raise ValueError("Input must be a positive integer")

    string = ""
    while number != 0:
        string = str(number % 2) + string
        number //= 2
    return string

# 10 - 1
def increment_assignment(assignment_info, name):
    # increments a counter for a student's name in a list of dictionaries
    # each dictionary has one value for sure - name with the student's name
    # the dictionary will have another key - counter if the student's name
    # has been used (we initialize it only once it is needed)

    # Check the validity of input
    if not isinstance(assignment_info, list) or not all(isinstance(student_dct, dict) for student_dct in assignment_info):
        raise ValueError("First argument must be a list of dictionaries")

    # Initialize counter if not already present
    for student_dct in assignment_info:
        if student_dct["name"] == name:
            if "counter" not in student_dct:
                student_dct["counter"] = 0
            student_dct["counter"] += 1
            return
    raise ValueError("Student name not found in assignment_info")

# 11 - 1
def delete_first_occurrences(lst, elem, n=3):
    # deletes the first n occurrences of an element in list lst
    # input is a non-empty list
    # elem specifies the element the occurrences of which should be deleted
    # n is the number of occurrences to be deleted

    # Check the validity of input
    if not isinstance(lst, list) or not lst or not all(isinstance(item, type(elem)) for item in lst):
        raise ValueError("First argument must be a non-empty list containing elements of the same type as the second argument")
    if n <= 0:
        raise ValueError("Number of occurrences to delete must be a positive integer")

    # Amend optimistic code
    count = 0
    while count < n:
        try:
            idx = lst.index(elem)
            del lst[idx]
            count += 1
        except ValueError:
            break

# 12 - 1
def is_a_number_plate(test_str):
    # checks if a string represents a number plate
    # number plate should have two capital letters,
    # three digits and two capital letter

    # Check the validity of input
    if not isinstance(test_str, str) or len(test_str) != 7:
        raise ValueError("Input must be a string of length 7")
    region = test_str[:2]
    num = test_str[2:5]
    code = test_str[-2:]

    if not (region.isalpha() and region.isupper() and code.isalpha() and code.isupper()):
        return False

    try:
        int(num)
    except ValueError:
        return False

    return 0 <= int(num) <= 999

# 13 - 1
def is_triangle(side_a, side_b, side_c):
    # checks if three numbers can represent the sides of a valid triangle
    # inputs should be positive numbers

    # Check the validity of input
    if not all(isinstance(side, (int, float)) and side > 0 for side in [side_a, side_b, side_c]):
        raise ValueError("All sides must be positive numbers")

    if side_a + side_b <= side_c or side_a + side_c <= side_b or side_b + side_c <= side_a:
        return False
    return True

# 14 - 1
def sum_of_n_numbers(n):
    # returns the sum of the first n numbers
    # n should be a positive integer

    # Check the validity of input
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Input must be a positive integer")

    result_sum = 0
    for i in range(1, n + 1):
        result_sum += i

    return result_sum

# 15 - 1
def is_composite(number):
    # checks if a number is a composite - has divisors apart from 1 and itself
    # input should be a positive integer

    # Check the validity of input and correct error in code
    if not isinstance(number, int) or number <= 1:
        raise ValueError("Input must be a positive integer greater than 1")

    for i in range(2, int(number**0.5) + 1):
        if number % i == 0:
            return True
    return False

# 16 - 1
def get_sum_of_digits(number_str):
    # calculates the sum of a number's digits
    # input should be a string representing a positive integer

    # Check the validity of input and amend optimistic code
    if not isinstance(number_str, str) or not number_str.isdigit():
        raise ValueError("Input must be a string representing a positive integer")

    sum_of_digits = 0
    for letter in number_str:
        sum_of_digits += int(letter)

    return sum_of_digits


# 17 - 1
def get_sum_of_multiples(max_number, number):
    # returns the sum of all multiples of number in interval [1, maxNumber]
    # both inputs should be positive integers

    # Check the validity of inputs and correct error in code
    if not isinstance(max_number, int) or not isinstance(number, int) or max_number <= 0 or number <= 0:
        raise ValueError("Both inputs must be positive integers")

    sum_of_multiples = 0

    for num in range(1, max_number + 1):
        if num % number == 0:
            sum_of_multiples += num

    return sum_of_multiples


# 18 - 1
def update_tuple(tup):
    # increments the last value of a tuple
    # tuple should have three values, the last one a number

    # Check the validity of input and correct error in code
    if not isinstance(tup, tuple) or len(tup) != 3 or not isinstance(tup[-1], int):
        raise ValueError("Input must be a tuple of three values, with the last one being a number")

    # Correct error in code
    tup_list = list(tup)
    tup_list[-1] += 1
    return tuple(tup_list)


# 19 - 1
def get_interesting_data(number1, number2):
    # returns the fraction of two numbers' product and fraction
    # both inputs should be positive integers

    # Check the validity of input and amend optimistic code
    if not isinstance(number1, int) or not isinstance(number2, int) or number1 <= 0 or number2 <= 0:
        raise ValueError("Both inputs must be positive integers")

    product = number1 * number2

    bigger = max(number1, number2)
    smaller = min(number1, number2)
    if smaller == 0:
        return float('inf')  # Division by zero error
    fraction = bigger / smaller

    return product / fraction


# 20 - 1
def get_product(lst):
    # calculates the product of all elements in a list
    # lst should be a list of 10 numbers

    # Check the validity of input and amend optimistic code
    if not isinstance(lst, list) or len(lst) != 10 or not all(isinstance(item, (int, float)) for item in lst):
        raise ValueError("Input must be a list of 10 numbers")

    product = 1

    for i in range(10):
        product *= lst[i]

    return product
