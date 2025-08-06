# 1
class ClassA:
    def __init__(self, value):
        self.value = value

    def foo(self):
        return self.value

    def bar(self):
        return "something"

# TODO: modify the definition so that ClassB is a subclass of ClassA
class ClassB:
    def __init__(self, value):
        # TODO: add superclass constructor call
        pass

        # TODO: override the foo method to return a multiple 
        # of the return value of the implementation from the superclass and the value 6 
        # Let the implementation contain a call to the foo method from the superclass

test_value = 8
testA = ClassA(test_value)
testB = ClassB(test_value)

# TODO: in the comments write from which class the method implementations will be made
print(testA.foo())  # implementation from class ...
print(testA.bar())  # implementation from class ...
print(testB.foo())  # implementation from class ...
print(testB.bar())  # implementation from class ...

# 2
class ClassA:
    def __init__(self, value):
        self.value = value

    def foo(self):
        return self.value

    def bar(self):
        return "something"

# TODO: modify the definition so that ClassB is a subclass of ClassA
class ClassB:
    def __init__(self, value):
        # TODO: add a call to the superclass constructor
        pass

    # TODO: rewrite the method foo so that it returns the fourth power
    # of the return value of the implementation from the superclass
    # the implementation should include a call to the foo method from the superclass

test_value = 3
testA = ClassA(test_value)
testB = ClassB(test_value)

# TODO: in the comments, write which class's implementation of the methods is executed
print(testA.foo())  # implementation from the class ...
print(testA.bar())  # implementation from the class ...
print(testB.foo())  # implementation from the class ...
print(testB.bar())  # implementation from the class ...

# 3
class ClassA:
    def __init__(self, value):
        self.value = value

    def foo(self):
        return self.value

    def bar(self):
        return "something"

# TODO: upravte definíciu tak, aby ClassB bola podtriedou ClassA
class ClassB:
    def __init__(self, value):
        # TODO: add a call to the superclass constructor
        pass

    # TODO: rewrite the method foo so that it returns the inverse
    # of the return value of the implementation from the superclass
    # the implementation should include a call to the foo method from the superclass

test_value = 25
testA = ClassA(test_value)
testB = ClassB(test_value)

# TODO: in the comments write from which class the method implementations will be made
print(testA.foo())  # implementation from class ...
print(testA.bar())  # implementation from class ...
print(testB.foo())  # implementation from class ...
print(testB.bar())  # implementation from class ...
