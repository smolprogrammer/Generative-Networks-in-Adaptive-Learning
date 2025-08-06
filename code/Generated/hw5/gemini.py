# 1
def get_first_letters(words):
    # Returns a list of the first letters of each word in the input list.
    # Input is a list of strings.
    first_letters = []
    for word in words:
        first_letters.append(word[1])  # Intentional error: Should be word[0]
    return first_letters

def test_get_first_letters():
   pass

test_get_first_letters()

# 2
def remove_negatives(numbers):
    # Removes negative numbers from a list.
    # Input is a list of numbers.
    # Returns non-negative list.
    non_negative_numbers = []
    for i in range(4):  # Intentional error: Should iterate over the list elements
        if numbers[i] >= 0:
            non_negative_numbers.append(numbers[i])
    return non_negative_numbers

def test_remove_negatives():
    pass

test_remove_negatives()

# 3 
def make_uppercase_dict(my_dict):
    # Converts all keys in a dictionary to uppercase.
    # Returns a new dictionary with all keys in uppercase.
    uppercase_dict = {}
    for key, value in my_dict.items():
        uppercase_dict[key.upper()] = value.upper()  # Intentional error: Should uppercase keys only
    return uppercase_dict


def test_make_uppercase_dict():
    pass

test_make_uppercase_dict()

# 4 
def find_minimum_index(numbers):
    # Returns the index of the minimum element in a list.
    min_index = 0
    # Only iterates through half the list (intentional error)
    for i in range(len(numbers) // 2):
        if numbers[i] < numbers[min_index]:
            min_index = i
    return min_index


def test_find_minimum_index():
  pass

test_find_minimum_index()

# 5
def get_middle_character(text):
    # Returns the middle character of a string (if odd length), otherwise returns the last character.
    # Input is a string(one word).
    text_length = len(text)
    if text_length % 2 == 0:
        return text[-1]
    middle_index = text_length // 2 # # This should be (text_length - 1) // 2

    return text[middle_index]

def test_get_middle_character():
    pass

test_get_middle_character()
