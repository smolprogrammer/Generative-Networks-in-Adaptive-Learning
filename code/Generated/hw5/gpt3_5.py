# 1 
def check_palindrome(input_str):
    # Checks if a given string is a palindrome.
    # Palindrome - a word, phrase, or sequence that reads the same backwards as forwards(madam, nurses run, ect.).
    # Input is a string.
    # Returns True if palindrome, False otherwise.
    return input_str == input_str[::-1]

def test_check_palindrome():
    pass

test_check_palindrome()

# 2
def merge_lists(lst1, lst2):
    # Merges two lists into one.
    # Input is two lists.
    # Returns a new list containing elements from both lists.
    return lst1 + lst2

def test_merge_lists():
    pass

test_merge_lists()

# 3
def calculate_power(base, exponent):
    # Calculates the power of a base to a given exponent.
    # Both inputs are integers.
    # Returns the result of base raised to the power of exponent.
    result = 1
    for _ in range(exponent):  # Logical error: should iterate exponent times
        result += base  # Incorrect operation: should multiply, not add
    return result

# 4
def find_longest_word(words):
    # Finds the longest word in a list of words.
    # Input is a list of strings.
    # Returns the longest word.
    longest_word = ''
    for word in words:
        if len(word) < len(longest_word):  # Logical error: should use greater than, not less than
            longest_word = word
    return longest_word

def test_find_longest_word():
    pass

test_find_longest_word()

# 5
def count_uppercase_letters(input_str):
    # Counts the number of uppercase letters in a string.
    # Input is a string.
    # Returns the count of uppercase letters.
    count = 0
    for char in input_str:
        if char.isupper():  # Error: should use += operator, not the =
            count = 1
    return count

def test_count_uppercase_letters():
    pass

test_count_uppercase_letters()
