# 1
def calculate_average(numbers):
    # Function calculates the average of a list of numbers
    # The list should contain at least one number
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)  # Potential logic error when list is empty

def test_calculate_average():
    pass

test_calculate_average()

# 2
def count_vowels(s):
    # Function counts the number of vowels in a string
    # Should be case-insensitive
    vowels = 'aeiou'
    count = 0
    for char in s.lower():
        if char in vowels:
            count += 1
    return count  # Potential error in vowel counting logic

def test_count_vowels():
    pass

test_count_vowels()

# 3
def validate_email(email):
    # Function checks if the given string is a valid email address
    parts = email.split("@")
    if len(parts) == 2 and "." in parts[1]:
        return True
    # Potential logic error in checking the validity of the email
    return False

def test_validate_email():
    pass

test_validate_email()

# 4
def reverse_string(s):
    # Function reverses a given string
    return s[::-1]  # Potential error in reversing logic for certain string cases

def test_reverse_string():
    pass

test_reverse_string()

# 5
def sum_even_numbers(numbers):
    # Function calculates the sum of even numbers in a list
    total = 0
    for number in numbers:
        if number % 2 == 0:
            total += number
    return total  # Potential logic error in even number identification

def test_sum_even_numbers():
    pass

test_sum_even_numbers()

# 6
def check_sorted_list(numbers):
    # Function checks if a list is sorted in ascending order
    for i in range(len(numbers) - 1):
        if numbers[i] > numbers[i + 1]:
            return False  # Potential logic error in determining sorted status
    return True

def test_check_sorted_list():
    pass

test_check_sorted_list()

# 7
def remove_duplicates(lst):
    # Function removes duplicate elements from a list
    unique_items = []
    for item in lst:
        if item not in unique_items:
            unique_items.append(item)
    return unique_items  # Potential error in duplicate removal logic

def test_remove_duplicates():
    pass

test_remove_duplicates()

# 8
def count_occurrences(lst):
    # Function counts the occurrences of each element in a list
    occurrences = {}
    for item in lst:
        if item in occurrences:
            occurrences[item] += 1
        else:
            occurrences[item] = 1
    return occurrences  # Potential error in counting logic

def test_count_occurrences():
    pass

test_count_occurrences()

# 9 
def concatenate_unique_elements(list1, list2):
    # Function concatenates unique elements from two lists
    result_list = list1[:]  # Start with a copy of the first list to avoid altering it
    for element in list2:
        if element not in result_list:
            result_list.append(element)
        # Potential logic error in ensuring uniqueness when appending
    return result_list

def test_concatenate_unique_elements():
    pass

test_concatenate_unique_elements()

# 10 
def generate_multiplication_table(n):
    # Function generates a multiplication table for numbers 1 through N
    table = []
    for i in range(1, n + 1):
        row = []
        for j in range(1, n + 1):
            row.append(i * j)
            # Potential logic error in generating or appending multiplication results
        table.append(row)
    return table

def test_generate_multiplication_table():
    # Implement tests here using assert statements
    pass

test_generate_multiplication_table()
