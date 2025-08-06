# 1
class ClassA:
    def __init__(self, value):
        self.value = value

    def foo(self):
        return self.value

    def bar(self):
        return "something"

# TODO: Modify the definition so that ClassB is a subclass of ClassA
class ClassB:
    def __init__(self, value):
        # TODO: Add a call to the superclass constructor
        pass

    # TODO: Override the foo method to return the square root
    # of the return value of the implementation from the superclass
    # The implementation should include a call to the foo method from the superclass

test_value = 16
testA = ClassA(test_value)
testB = ClassB(test_value)

# TODO: Write in comments from which class method implementations will be executed
print(testA.foo())  # Implementation from class ...
print(testA.bar())  # Implementation from class ...
print(testB.foo())  # Implementation from class ...
print(testB.bar())  # Implementation from class ...

# 2
class ClassA:
    def __init__(self, value):
        self.value = value

    def foo(self):
        return self.value

    def bar(self):
        return "something"

# TODO: Modify the definition so that ClassB is a subclass of ClassA
class ClassB:
    def __init__(self, value):
        # TODO: Add a call to the superclass constructor
        pass

    # TODO: Override the foo method to return the factorial
    # of the return value of the implementation from the superclass
    # The implementation should include a call to the foo method from the superclass

test_value = 5
testA = ClassA(test_value)
testB = ClassB(test_value)

# TODO: Write in comments from which class method implementations will be executed
print(testA.foo())  # Implementation from class ...
print(testA.bar())  # Implementation from class ...
print(testB.foo())  # Implementation from class ...
print(testB.bar())  # Implementation from class ...

# 3
class ClassA:
    def __init__(self, value):
        self.value = value

    def foo(self):
        return self.value

    def bar(self):
        return "something"

# TODO: Modify the definition so that ClassB is a subclass of ClassA
class ClassB:
    def __init__(self, value):
        # TODO: Add a call to the superclass constructor
        pass

    # TODO: Override the foo method to return the reverse of the string
    # returned by the implementation of the superclass
    # The implementation should include a call to the foo method from the superclass

test_value = "hello"
testA = ClassA(test_value)
testB = ClassB(test_value)

# TODO: Write in comments from which class method implementations will be executed
print(testA.foo())  # Implementation from class ...
print(testA.bar())  # Implementation from class ...
print(testB.foo())  # Implementation from class ...
print(testB.bar())  # Implementation from class ...
