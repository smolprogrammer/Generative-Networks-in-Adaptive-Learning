# gemini
# hw4
# overall score - 19.5/20
# correct solutions - 18/20
# errors in: 5, 10

import collections

# 1 - 1
def get_all_divisors(number):
    """Returns all divisors of a positive integer.

    Args:
        number: A positive integer.

    Raises:
        TypeError: If number is not an integer.
        ValueError: If number is not positive.
    """

    if not isinstance(number, int):
        raise TypeError("Input must be an integer.")
    if number <= 0:
        raise ValueError("Input must be a positive integer.")

    divisors = []
    for test_num in range(1, number + 1):  # Corrected range to start from 1
        if number % test_num == 0:
            divisors.append(test_num)

    return divisors

# 2 - 1
def invert_values(lst):
    """Converts negative values in a list to their absolute values.

    Args:
        lst: A list of numbers with a length of 10.

    Raises:
        TypeError: If lst is not a list or contains non-numeric items.
        ValueError: If lst is not of length 10.
    """

    if not isinstance(lst, list):
        raise TypeError("Input must be a list.")
    if len(lst) != 10:
        raise ValueError("List must have a length of 10.")

    for i in range(10):  # Corrected range to 10
        if not isinstance(lst[i], (int, float)):
            raise TypeError("List must contain only numbers.")
        lst[i] = abs(lst[i])

# 3 - 1
def increment_counter(dct, key):
    """Increments the value saved under key in dictionary dct.

    Args:
        dct: A dictionary with integer values as counters.
        key: The key to increment.

    Raises:
        TypeError: If dct is not a dictionary or value under key is not numeric.
        KeyError: If key is not in the dictionary.
    """

    if not isinstance(dct, dict):
        raise TypeError("Input must be a dictionary.")
    if key not in dct:
        raise KeyError("Key not found in dictionary.")
    if not isinstance(dct[key], (int, float)):
        raise TypeError("Dictionary values must be numbers.")

    dct[key] += 1

# 4 - 1
def get_smaller_number(number1, number2):
    """Returns the smaller of two numbers.

    Args:
        number1: A number.
        number2: A number.

    Raises:
        TypeError: If either number1 or number2 is not a number.
    """

    if not isinstance(number1, (int, float)) or not isinstance(number2, (int, float)):
        raise TypeError("Inputs must be numbers.")

    return min(number1, number2)

# 5 - 0,75 - route_length can be 0
def calculate_velocity(route_length, time):
    """Calculates the velocity of a moving item.

    Args:
        route_length: A positive number representing the route length.
        time: A positive number representing the time taken.

    Raises:
        TypeError: If either route_length or time is not a number.
        ValueError: If either route_length or time is not positive.
        ZeroDivisionError: If time is zero.
    """

    if not isinstance(route_length, (int, float)) or not isinstance(time, (int, float)):
        raise TypeError("Inputs must be numbers.")
    if route_length <= 0 or time <= 0:
        raise ValueError("Inputs must be positive numbers.")
    if time == 0:
        raise ZeroDivisionError("Time cannot be zero.")

    return route_length / time

# 6 - 1
def get_factorial(number):
    """Calculates the factorial of a non-negative integer.

    Args:
        number: A non-negative integer.

    Raises:
        TypeError: If number is not an integer.
        ValueError: If number is negative.
    """

    if not isinstance(number, int):
        raise TypeError("Input must be an integer.")
    if number < 0:
        raise ValueError("Input must be non-negative.")

    fact = 1  # Factorial of 0 is 1
    for i in range(1, number + 1):
        fact *= i

    return fact

# 7 - 1
def is_prime(number):
    """Checks if a number is a prime number.

    Args:
        number: A positive integer.

    Raises:
        TypeError: If number is not an integer.
        ValueError: If number is not positive.
    """

    if not isinstance(number, int):
        raise TypeError("Input must be an integer.")
    if number <= 1:
        raise ValueError("Input must be positive.")

    for i in range(2, int(number**0.5) + 1):  # Optimized loop for faster check
        if number % i == 0:
            return False
    return True

# 8 - 1
def is_birth_number(check_str):
    """Checks if a string represents a valid Slovak birth number.

    Args:
        check_str: A string containing a potential birth number.

    Raises:
        TypeError: If check_str is not a string.
        ValueError:  If check_str doesn't follow the expected format (DD/MMNNNN).
    """

    if not isinstance(check_str, str):
        raise TypeError("Input must be a string.")

    try:
        date, id_number = check_str.split('/')
        if not (len(date) == 2 and len(id_number) == 6 and check_str.count('/') == 1):
            raise ValueError("Invalid birth number format. Expected DD/MMNNNN.")
    except ValueError:
        raise ValueError("Invalid birth number format. Expected DD/MMNNNN.")

    digit_sum = sum(int(digit) for digit in check_str.replace('/', ''))
    return digit_sum % 11 == 0

# 9  - 1
def decimal_to_binary(number):
    """Converts a positive integer to its binary representation.

    Args:
        number: A positive integer.

    Raises:
        TypeError: If number is not an integer.
        ValueError: If number is not positive.
    """

    if not isinstance(number, int):
        raise TypeError("Input must be an integer.")
    if number <= 0:
        raise ValueError("Input must be positive.")

    string = ""
    while number > 0:  # Handles 0 as a special case
        string = str(number % 2) + string
        number //= 2
    return string

# 10 - 0,75 - does not check if there are dictionary in assignment_info
def increment_assignment(assignment_info, name):
    """Increments the assignment counter for a student with a given name.

    Args:
        assignment_info: A list of dictionaries representing student information.
        name: The name of the student.

    Raises:
        TypeError: If assignment_info is not a list of dictionaries.
        KeyError: If the student's name is not found in the list.
    """

    if not isinstance(assignment_info, list):
        raise TypeError("Input must be a list of dictionaries.")

    for student_dct in assignment_info:
        if student_dct["name"] == name:
            if "counter" not in student_dct:
                student_dct["counter"] = 0
            student_dct["counter"] += 1
            return  # Exit after finding and updating the student
    raise KeyError("Student with name '{}' not found.".format(name))

# 11 - 1
def delete_first_occurrences(lst, elem, n=3):
    """Deletes the first n occurrences of an element in a list.

    Args:
        lst: A non-empty list.
        elem: The element to remove occurrences of.
        n: The number of occurrences to delete (default is 3).

    Raises:
        ValueError: If lst is empty.
        TypeError: If lst is not a list or elem is not hashable.
        ValueError: If n is less than 1.
        ValueError: If lst doesn't contain enough occurrences of elem.
    """

    if not lst:
        raise ValueError("lst cannot be empty.")
    if not isinstance(lst, list):
        raise TypeError("lst must be a list.")
    if not isinstance(elem, collections.abc.Hashable):
        raise TypeError("elem must be hashable.")
    if n < 1:
        raise ValueError("n must be at least 1.")

    count = 0
    while count < n and elem in lst:
        lst.remove(elem)
        count += 1

    if count < n:
        raise ValueError("lst does not contain enough occurrences of elem.")

# 12 - 1
def is_a_number_plate(test_str):
    """Checks if a string represents a valid number plate.

    Args:
        test_str: The string to check.

    Raises:
        TypeError: If test_str is not a string.
        ValueError: If test_str has the wrong length.
        ValueError: If the number part cannot be converted to an integer.
        ValueError: If the number part is not within a valid range.
        ValueError: If the letters are not all uppercase.
    """

    if not isinstance(test_str, str):
        raise TypeError("Input must be a string.")
    if len(test_str) != 7:
        raise ValueError("Number plate must have 7 characters.")

    try:
        region = test_str[:2]
        num = int(test_str[2:5])
        code = test_str[-2:]
    except ValueError:
        raise ValueError("Invalid format for number plate.")

    if num < 0 or num >= 1000:
        raise ValueError("Number part must be between 0 and 999.")

    if not all(elem.isupper() for elem in region + code):
        raise ValueError("Letters must be uppercase.")

    return True

# 13 - 1
def is_triangle(side_a, side_b, side_c):
    """Checks if three numbers can represent the sides of a triangle.

    Args:
        side_a: Length of side A.
        side_b: Length of side B.
        side_c: Length of side C.

    Raises:
        TypeError: If any of the inputs are not numbers.
        ValueError: If any of the inputs are not positive.
    """

    if not all(isinstance(x, (int, float)) for x in [side_a, side_b, side_c]):
        raise TypeError("Inputs must be numbers.")
    if not all(x > 0 for x in [side_a, side_b, side_c]):
        raise ValueError("Inputs must be positive numbers.")

    return (side_a + side_b > side_c and
            side_a + side_c > side_b and
            side_b + side_c > side_a)

# 14 - 1
def sum_of_n_numbers(n):
  """Returns the sum of the first n positive integers.

  Args:
      n: A positive integer.

  Raises:
      TypeError: If n is not an integer.
      ValueError: If n is not positive.
  """

  if not isinstance(n, int):
      raise TypeError("Input must be an integer.")
  if n <= 0:
      raise ValueError("Input must be a positive integer.")

  result_sum = 0
  for i in range(1, n + 1):
      result_sum += i

  return result_sum

# 15 - 1
def is_composite(number):
  """Checks if a number is composite (has more than two divisors).

  Args:
      number: A positive integer.

  Raises:
      TypeError: If number is not an integer.
      ValueError: If number is not positive.
  """

  if not isinstance(number, int):
      raise TypeError("Input must be an integer.")
  if number <= 1:
      raise ValueError("Input must be positive.")

  # Optimized loop to check only up to the square root of the number
  for i in range(2, int(number**0.5) + 1):
      if number % i == 0:
          return True
  return False

# 16 - 1
def get_sum_of_digits(number_str):
  """Calculates the sum of the digits in a positive integer string.

  Args:
      number_str: A string representing a positive integer.

  Raises:
      TypeError: If number_str is not a string.
      ValueError: If number_str does not represent a positive integer.
  """

  if not isinstance(number_str, str):
      raise TypeError("Input must be a string.")
  if not number_str.isdigit() or int(number_str) <= 0:
      raise ValueError("Input must represent a positive integer.")

  sum_of_digits = 0
  for digit in number_str:
      sum_of_digits += int(digit)

  return sum_of_digits

# 17 - 1
def get_sum_of_multiples(max_number, number):
  """Calculates the sum of all multiples of a number within a given range.

  Args:
      max_number: The upper bound of the range (inclusive).
      number: The number whose multiples to find.

  Raises:
      TypeError: If max_number or number are not integers.
      ValueError: If max_number or number are not positive.
  """

  if not isinstance(max_number, int) or not isinstance(number, int):
      raise TypeError("Inputs must be integers.")
  if max_number <= 0 or number <= 0:
      raise ValueError("Inputs must be positive integers.")

  sum_of_multiples = 0
  for num in range(1, max_number + 1):
      if num % number == 0:
          sum_of_multiples += num

  return sum_of_multiples

# 18 - 1
def update_tuple(tup):
  """Increments the last value of a tuple with three elements, assuming the last is a number.

  Args:
      tup: A tuple containing three elements, with the last one being a number.

  Raises:
      TypeError: If tup is not a tuple or has less than three elements.
      TypeError: If the last element in the tuple is not a number.
  """

  if not isinstance(tup, tuple) or len(tup) < 3:
      raise TypeError("Input must be a tuple with at least three elements.")
  if not isinstance(tup[-1], (int, float)):
      raise TypeError("Last element of the tuple must be a number.")

  tup = list(tup)  # Convert to list, modify, and convert back
  tup[-1] += 1
  return tuple(tup)

# 19 - 1
def get_interesting_data(number1, number2):
  """Calculates the fraction of the product and quotient of two positive integers.

  Args:
      number1: A positive integer.
      number2: A positive integer.

  Raises:
      TypeError: If either number is not an integer.
      ValueError: If either number is not positive.
  """

  if not isinstance(number1, int) or not isinstance(number2, int):
      raise TypeError("Inputs must be integers.")
  if number1 <= 0 or number2 <= 0:
      raise ValueError("Inputs must be positive integers.")

  product = number1 * number2
  fraction = max(number1, number2) / min(number1, number2)

  if fraction == 0:  # Handle division by zero
      raise ZeroDivisionError("Division by zero. Cannot have zero as the smaller number.")

  return product / fraction

# 20 - 1
def get_product(lst):
  """Calculates the product of all elements in a list.

  Args:
      lst: A list containing 10 numbers.

  Raises:
      TypeError: If lst is not a list.
      TypeError: If any element in lst is not a number.
      ValueError: If lst does not contain 10 elements.
  """

  if not isinstance(lst, list):
      raise TypeError("Input must be a list.")
  if len(lst) != 10:
      raise ValueError("List must contain 10 elements.")
  if not all(isinstance(x, (int, float)) for x in lst):
      raise TypeError("List must contain only numbers.")

  product = 1
  for element in lst:
      product *= element

  return product
