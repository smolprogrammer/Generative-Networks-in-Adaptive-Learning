# claude 3 sonnet
# hw4
# overall score - 19.5/20
# correct solutions - 18/20
# errors in: 2, 13

# 1. The function should return all divisors of a positive integer
# Input - number should be a positive integer
# TODO: check the validity of input, remove error in code
# e.g. what if number is not a positive integer? - 1
def get_all_divisors(number):
   # Check if the input is a positive integer
   if not isinstance(number, int) or number < 1:
       raise ValueError("Input should be a positive integer.")

   divisors = []
   for test_num in range(1, number + 1):
       if number % test_num == 0:
           divisors.append(test_num)
   return divisors

# 2. Converts negative values in a list to their absolute value
# lst should be of length 10 and should contain only numbers
# TODO: check the validity of input, verify expectations of code
# e.g. what if lst is of bad length? what if items are not numbers? - 0.75 - should also check the type of the list, not directly just the elements within
def invert_values(lst):
   # Check if the list has a length of 10
   if len(lst) != 10:
       raise ValueError("Input list should have a length of 10.")

   # Check if all elements in the list are numbers
   for item in lst:
       if not isinstance(item, (int, float)):
           raise ValueError("Input list should contain only numbers.")

   for i in range(10):
       lst[i] = abs(lst[i])

# 3. Increments the value saved under key in dictionary dct
# Dictionary values should be integers serving as counters
# TODO: check the validity of input, verify expectations of code
# e.g. what if dct is not a dictionary? what if key is not in dictionary?
# what if value under key is not a number? - 1
def increment_counter(dct, key):
   # Check if dct is a dictionary
   if not isinstance(dct, dict):
       raise ValueError("Input should be a dictionary.")

   # Check if key exists in the dictionary
   if key not in dct:
       raise KeyError(f"Key '{key}' does not exist in the dictionary.")

   # Check if the value under the key is a number
   if not isinstance(dct[key], (int, float)):
       raise ValueError("Value under the key should be a number.")

   dct[key] += 1

# 4. Should return the smaller one of two numbers
# Input should be two numbers
# TODO: check the validity of input
# e.g. what if number1 or number2 is not a number? - 1
def get_smaller_number(number1, number2):
   # Check if inputs are numbers
   if not isinstance(number1, (int, float)) or not isinstance(number2, (int, float)):
       raise ValueError("Inputs should be numbers.")

   return min(number1, number2)

# 5. Function calculates the velocity of a moving item
# Two inputs should be positive numbers
# TODO: check the validity of input
# e.g. what if route_length or time is not a number? - 1
def calculate_velocity(route_length, time):
   # Check if inputs are positive numbers
   if not isinstance(route_length, (int, float)) or route_length < 0:
       raise ValueError("Route length should be a positive number.")
   if not isinstance(time, (int, float)) or time <= 0:
       raise ValueError("Time should be a positive number.")

   return route_length / time

# 6. Calculates the factorial of a number
# Input should be a positive integer
# Factorial of 0 should be 1
# TODO: check the validity of input, remove error in code
# e.g. what if number is not a positive integer? - 1
def get_factorial(number):
   # Check if the input is a positive integer
   if not isinstance(number, int) or number < 0:
       raise ValueError("Input should be a positive integer.")

   fact = 1
   if number == 0:
       return fact

   for i in range(1, number + 1):
       fact *= i
   return fact

# 7. Checks if a number is a prime - has no dividors apart from 1 and itself
# Number should be a positive integer
# TODO: check the validity of input, remove error in code
# e.g. what if number is not a positive integer? - 1
def is_prime(number):
   # Check if the input is a positive integer
   if not isinstance(number, int) or number < 2:
       raise ValueError("Input should be a positive integer greater than 1.")

   for i in range(2, int(number ** 0.5) + 1):
       if number % i == 0:
           return False
   return True

# 8. Check if a string represents a birth number
# Valid birth number:
# Has a '/' on position 7
# Sum of digits is divisible by 11
# TODO: check the validity of input, remove error in code
# e.g. what if check_str is not a string? what if it doesn't contain a /?
# what if it doesn't contain only digits? - 1
def is_birth_number(check_str):
   # Check if the input is a string
   if not isinstance(check_str, str):
       raise ValueError("Input should be a string.")

   # Check if the string contains a '/'
   if '/' not in check_str:
       raise ValueError("Input string should contain a '/'.")

   # Check if the string contains only digits and a '/'
   if not all(char.isdigit() or char == '/' for char in check_str):
       raise ValueError("Input string should contain only digits and a '/'.")

   # Split the string into date and id_number
   date, id_number = check_str.split('/')

   digit_sum = 0
   for digit in date + id_number:
       if digit != '/':
           digit_sum += int(digit)

   return digit_sum % 11 == 0

# 9. Converts a decimal positive integer to binary
# Input should be a positive integer
# TODO: check the validity of input
# e.g. what if number is not a positive integer? - 1
def decimal_to_binary(number):
   # Check if the input is a positive integer
   if not isinstance(number, int) or number < 0:
       raise ValueError("Input should be a positive integer.")

   string = ""
   while number != 0:
       string = str(number % 2) + string
       number //= 2
   return string or "0"

# 10. Increments a counter for a student's name in a list of dictionaries
# Each dictionary has one value for sure - name with the student's name
# The dictionary will have another key - counter if the student's name
# has been used (we initialize it only once it is needed)
# TODO: check the validity of input, remove optimistic code
# e.g. what if assignment_info is not a list of dictionaries?
# what if we cannot find the student in the list? what if a dictionary
# does not have the key counter? - 1
def increment_assignment(assignment_info, name):
   # Check if assignment_info is a list of dictionaries
   if not isinstance(assignment_info, list) or not all(isinstance(dct, dict) for dct in assignment_info):
       raise ValueError("Input should be a list of dictionaries.")

   # Check if the student exists in the list
   student_found = False
   for student_dct in assignment_info:
       if "name" not in student_dct:
           raise KeyError("Dictionary does not have the 'name' key.")

       if student_dct["name"] == name:
           student_found = True
           if "counter" not in student_dct:
               student_dct["counter"] = 1
           else:
               if not isinstance(student_dct["counter"], int):
                   raise ValueError("Value under the 'counter' key should be an integer.")
               student_dct["counter"] += 1
           break

   if not student_found:
       raise ValueError(f"Student with name '{name}' not found in the list.")
   
# 11. Deletes the first n occurrences of an element in list lst
# Input is a non-empty list
# elem specifies the element the occurrences of which should be deleted
# n is the number of occurrences to be deleted
# TODO: check the validity of input, amend optimistic code
# e.g. what if parameters are of the wrong type? what if lst does not have
# the required number of occurrences of elem? - 1
def delete_first_occurrences(lst, elem, n=3):
   # Check if lst is a list and is not empty
   if not isinstance(lst, list) or not lst:
       raise ValueError("Input should be a non-empty list.")

   # Check if elem is of the same type as elements in the list
   elem_type = type(lst[0])
   if not isinstance(elem, elem_type):
       raise ValueError("Element to be deleted should be of the same type as elements in the list.")

   # Check if n is an integer and greater than 0
   if not isinstance(n, int) or n < 1:
       raise ValueError("Number of occurrences to be deleted should be a positive integer.")

   count = 0
   i = 0
   while count < n and i < len(lst):
       if lst[i] == elem:
           lst.pop(i)
           count += 1
       else:
           i += 1

# 12. Checks if a string represents a number plate
# Number plate should have two capital letters,
# three digits and two capital letters
# TODO: check the validity of input, amend optimistic code
# e.g. what if test_str is not a string or has wrong length?
# what if we cannot generate a number with int() for the variable num? - 1
def is_a_number_plate(test_str):
   # Check if test_str is a string
   if not isinstance(test_str, str):
       raise ValueError("Input should be a string.")

   # Check if the length of the string is 7
   if len(test_str) != 7:
       return False

   # Extract the region, num, and code from the string
   region = test_str[:2]
   num = test_str[2:5]
   code = test_str[-2:]

   # Check if region and code are capital letters
   for elem in region + code:
       if not elem.isupper():
           return False

   # Check if num is a valid number between 0 and 999
   try:
       num = int(num)
       if num < 0 or num >= 1000:
           return False
   except ValueError:
       return False

   return True

# 13. Checks if three numbers can represent the sides of a valid triangle
# Inputs should be positive numbers
# TODO: check the validity of input - are all sides positive numbers? - 0,75 - type check is missing
def is_triangle(side_a, side_b, side_c):
   # Check if all sides are positive numbers
   if side_a <= 0 or side_b <= 0 or side_c <= 0:
       raise ValueError("All sides should be positive numbers.")

   if side_a + side_b < side_c:
       return False
   if side_a + side_c < side_b:
       return False
   if side_b + side_c < side_a:
       return False
   return True

# 14. Returns the sum of the first n numbers
# n should be a positive integer
# TODO: check the validity of input - is n a positive number? - 1
def sum_of_n_numbers(n):
   # Check if n is a positive integer
   if not isinstance(n, int) or n < 1:
       raise ValueError("Input should be a positive integer.")

   result_sum = 0
   for i in range(1, n + 1):
       result_sum += i
   return result_sum

# 15. Checks if a number is a composite - has dividors apart from 1 and itself
# Input should be a positive integer
# TODO: check the validity of input, correct error in code
# e.g. Is number a positive integer? - 1
def is_composite(number):
   # Check if the input is a positive integer
   if not isinstance(number, int) or number < 2:
       raise ValueError("Input should be a positive integer greater than 1.")

   for i in range(2, int(number ** 0.5) + 1):
       if number % i == 0:
           return True
   return False

# 16. Calculates the sum of a number's digits
# Input should be a string representing a positive integer
# TODO: check the validity of input, amend optimistic code
# e.g. Is number_str representing a positive integer?
# What if we cannot convert an element to an integer? - 1
def get_sum_of_digits(number_str):
   # Check if number_str is a string
   if not isinstance(number_str, str):
       raise ValueError("Input should be a string.")

   # Check if number_str represents a positive integer
   if not number_str.isdigit() or not number_str:
       raise ValueError("Input should be a string representing a positive integer.")

   sum_of_digits = 0
   for digit in number_str:
       try:
           sum_of_digits += int(digit)
       except ValueError:
           raise ValueError("Input string should contain only digits.")

   return sum_of_digits

# 17. Returns the sum of all multiples of number in interval [1, maxNumber]
# Both inputs should be positive integers
# TODO: check the validity of inputs, correct error in code
# e.g. what if max_number and number are not positive integers? - 1
def get_sum_of_multiples(max_number, number):
   # Check if max_number and number are positive integers
   if not isinstance(max_number, int) or max_number < 1:
       raise ValueError("Max number should be a positive integer.")
   if not isinstance(number, int) or number < 1:
       raise ValueError("Number should be a positive integer.")

   sum_of_multiples = 0
   for num in range(1, max_number + 1):
       if num % number == 0:
           sum_of_multiples += num
   return sum_of_multiples

# 18. Increments the last value of a tuple
# Tuple should have three values, the last one a number
# TODO: check the validity of input, correct error in code
# e.g. Is tup a tuple of three values? Is the last value a number? - 1
def update_tuple(tup):
   # Check if tup is a tuple of length 3
   if not isinstance(tup, tuple) or len(tup) != 3:
       raise ValueError("Input should be a tuple of length 3.")

   # Check if the last value is a number
   if not isinstance(tup[-1], (int, float)):
       raise ValueError("Last value of the tuple should be a number.")

   return tup[:-1] + (tup[-1] + 1,)

# 19. Returns the fraction of two numbers' product and fraction
# Both inputs should be positive integers
# TODO: check the validity of input, amend optimistic code
# e.g. Are both numbers positive integers? What if the smaller number is 0? - 1
def get_interesting_data(number1, number2):
   # Check if both numbers are positive integers
   if not isinstance(number1, int) or number1 < 1:
       raise ValueError("First number should be a positive integer.")
   if not isinstance(number2, int) or number2 < 1:
       raise ValueError("Second number should be a positive integer.")

   product = number1 * number2
   bigger = max(number1, number2)
   smaller = min(number1, number2)

   # Check if the smaller number is 0
   if smaller == 0:
       raise ZeroDivisionError("Fraction with 0 in the denominator is not defined.")

   fraction = bigger / smaller
   return product / fraction

# 20. Calculates the product of all elements in a list
# lst should be a list of 10 numbers
# TODO: check the validity of input, amend optimistic code
# e.g. Is lst a list? Does it contain only numbers?
# What if it does not contain 10 numbers? - 1
def get_product(lst):
   # Check if lst is a list
   if not isinstance(lst, list):
       raise ValueError("Input should be a list.")

   # Check if lst contains 10 elements
   if len(lst) != 10:
       raise ValueError("List should contain 10 elements.")

   # Check if all elements are numbers
   for elem in lst:
       if not isinstance(elem, (int, float)):
           raise ValueError("List should contain only numbers.")

   product = 1
   for i in range(10):
       product *= lst[i]

   return product
