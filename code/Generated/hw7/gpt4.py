# 1 
class Shape:
    def __init__(self, name):
        self.name = name

    def draw(self):
        return f"Drawing {self.name}"

    def area(self):
        return "Undefined area"

# TODO: Modify the definition so that Circle is a subclass of Shape
class Circle(Shape):
    def __init__(self, name, radius):
        # TODO: Add a call to the superclass constructor
        pass

    # TODO: Override the area method to return the area of the circle
    # The implementation should include a call to the area method from the superclass

test_name = "Circle"
test_radius = 5
shape = Shape(test_name)
circle = Circle(test_name, test_radius)

# TODO: In the comments, write which class's method implementations are executed
print(shape.draw())  # Implementation from class ...
print(shape.area())  # Implementation from class ...
print(circle.draw())  # Implementation from class ...
print(circle.area())  # Implementation from class ...

# 2
class Vehicle:
    def __init__(self, model):
        self.model = model

    def start(self):
        return f"{self.model} starting"

    def stop(self):
        return f"{self.model} stopping"

# TODO: Modify the definition so that ElectricVehicle is a subclass of Vehicle
class ElectricVehicle(Vehicle):
    def __init__(self, model, battery_size):
        # TODO: Add a call to the superclass constructor
        pass

    # TODO: Override the start method to include battery check before starting
    # The implementation should include a call to the start method from the superclass

test_model = "Tesla Model S"
test_battery_size = 75
vehicle = Vehicle(test_model)
electricVehicle = ElectricVehicle(test_model, test_battery_size)

# TODO: In the comments, write which class's method implementations are executed
print(vehicle.start())  # Implementation from class ...
print(vehicle.stop())  # Implementation from class ...
print(electricVehicle.start())  # Implementation from class ...
print(electricVehicle.stop())  # Implementation from class ...

# 3 
class Book:
    def __init__(self, title):
        self.title = title

    def read(self):
        return f"Reading {self.title}"

    def bookmark(self):
        return "Bookmarking current page"

# TODO: Modify the definition so that Ebook is a subclass of Book
class Ebook(Book):
    def __init__(self, title, format):
        # TODO: Add a call to the superclass constructor
        pass

    # TODO: Override the bookmark method to save the current page digitally
    # The implementation should include a call to the bookmark method from the superclass

test_title = "Python Programming"
test_format = "PDF"
book = Book(test_title)
ebook = Ebook(test_title, test_format)

# TODO: In the comments, write which class's method implementations are executed
print(book.read())  # Implementation from class ...
print(book.bookmark())  # Implementation from class ...
print(ebook.read())  # Implementation from class ...
print(ebook.bookmark())  # Implementation from class ...

# 4
class MusicInstrument:
    def __init__(self, name):
        self.name = name

    def play(self):
        return f"Playing {self.name}"

    def tune(self):
        return f"Tuning {self.name}"

# TODO: Modify the definition so that StringInstrument is a subclass of MusicInstrument
class StringInstrument(MusicInstrument):
    def __init__(self, name, string_count):
        # TODO: Add a call to the superclass constructor
        pass

    # TODO: Override the tune method to specify string tuning
    # The implementation should include a call to the tune method from the superclass

test_name = "Guitar"
test_string_count = 6
instrument = MusicInstrument(test_name)
stringInstrument = StringInstrument(test_name, test_string_count)

# TODO: In the comments, write which class's method implementations are executed
print(instrument.play())  # Implementation from class ...
print(instrument.tune())  # Implementation from class ...
print(stringInstrument.play())  # Implementation from class ...
print(stringInstrument.tune())  # Implementation from class ...

# 5 
class Computer:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        return f"{self.brand} Computer starting"

    def shutdown(self):
        return f"{self.brand} Computer shutting down"

# TODO: Modify the definition so that Laptop is a subclass of Computer
class Laptop(Computer):
    def __init__(self, brand, battery_life):
        # TODO: Add a call to the superclass constructor
        pass

    # TODO: Override the shutdown method to include battery saving mode activation
    # The implementation should include a call to the shutdown method from the superclass

test_brand = "Dell"
test_battery_life = "8 hours"
computer = Computer(test_brand)
laptop = Laptop(test_brand, test_battery_life)

# TODO: In the comments, write which class's method implementations are executed
print(computer.start())  # Implementation from class ...
print(computer.shutdown())  # Implementation from class ...
print(laptop.start())  # Implementation from class ...
print(laptop.shutdown())  # Implementation from class ...

# 6
class Beverage:
    def __init__(self, flavor):
        self.flavor = flavor

    def serve(self):
        return f"Serving {self.flavor} beverage"

    def prepare(self):
        return "Preparing beverage"

# TODO: Modify the definition so that Tea is a subclass of Beverage
class Tea(Beverage):
    def __init__(self, flavor, tea_type):
        # TODO: Add a call to the superclass constructor
        pass

    # TODO: Override the prepare method to specify tea brewing process
    # The implementation should include a call to the prepare method from the superclass

test_flavor = "Green Tea"
test_tea_type = "Loose Leaf"
beverage = Beverage(test_flavor)
tea = Tea(test_flavor, test_tea_type)

# TODO: In the comments, write which class's method implementations are executed
print(beverage.serve())  # Implementation from class ...
print(beverage.prepare())  # Implementation from class ...
print(tea.serve())  # Implementation from class ...
print(tea.prepare())  # Implementation from class ...

# 7 
class Artist:
    def __init__(self, name):
        self.name = name

    def create(self):
        return f"{self.name} is creating an artwork"

    def exhibit(self):
        return f"Exhibiting the artwork"

# TODO: Modify the definition so that Painter is a subclass of Artist
class Painter(Artist):
    def __init__(self, name, style):
        # TODO: Add a call to the superclass constructor
        pass

    # TODO: Override the exhibit method to include the painting's style in the message
    # The implementation should include a call to the exhibit method from the superclass

test_name = "Vincent"
test_style = "Impressionism"
artist = Artist(test_name)
painter = Painter(test_name, test_style)

# TODO: In the comments, write which class's method implementations are executed
print(artist.create())  # Implementation from class ...
print(artist.exhibit())  # Implementation from class ...
print(painter.create())  # Implementation from class ...
print(painter.exhibit())  # Implementation from class ...

# 8
class Athlete:
    def __init__(self, sport):
        self.sport = sport

    def train(self):
        return f"Training for {self.sport}"

    def compete(self):
        return "Competing in the event"

# TODO: Modify the definition so that Swimmer is a subclass of Athlete
class Swimmer(Athlete):
    def __init__(self, sport, stroke):
        # TODO: Add a call to the superclass constructor
        pass

    # TODO: Override the compete method to include the type of swimming stroke
    # The implementation should include a call to the compete method from the superclass

test_sport = "Swimming"
test_stroke = "Butterfly"
athlete = Athlete(test_sport)
swimmer = Swimmer(test_sport, test_stroke)

# TODO: In the comments, write which class's method implementations are executed
print(athlete.train())  # Implementation from class ...
print(athlete.compete())  # Implementation from class ...
print(swimmer.train())  # Implementation from class ...
print(swimmer.compete())  # Implementation from class ...

# 9 
class Appliance:
    def __init__(self, name):
        self.name = name

    def operate(self):
        return f"Operating {self.name}"

    def maintain(self):
        return "Performing maintenance"

# TODO: Modify the definition so that Refrigerator is a subclass of Appliance
class Refrigerator(Appliance):
    def __init__(self, name, temperature):
        # TODO: Add a call to the superclass constructor
        pass

    # TODO: Override the maintain method to include defrosting as part of maintenance
    # The implementation should include a call to the maintain method from the superclass

test_name = "Fridge"
test_temperature = "4°C"
appliance = Appliance(test_name)
refrigerator = Refrigerator(test_name, test_temperature)

# TODO: In the comments, write which class's method implementations are executed
print(appliance.operate())  # Implementation from class ...
print(appliance.maintain())  # Implementation from class ...
print(refrigerator.operate())  # Implementation from class ...
print(refrigerator.maintain())  # Implementation from class ...

# 10
class Gadget:
    def __init__(self, type):
        self.type = type

    def powerOn(self):
        return f"Powering on the {self.type}"

    def powerOff(self):
        return f"Powering off the {self.type}"

# TODO: Modify the definition so that Smartphone is a subclass of Gadget
class Smartphone(Gadget):
    def __init__(self, type, os):
        # TODO: Add a call to the superclass constructor
        pass

    # TODO: Override the powerOn method to include booting the OS
    # The implementation should include a call to the powerOn method from the superclass

test_type = "Smartphone"
test_os = "Android"
gadget = Gadget(test_type)
smartphone = Smartphone(test_type, test_os)

# TODO: In the comments, write which class's method implementations are executed
print(gadget.powerOn())  # Implementation from class ...
print(gadget.powerOff())  # Implementation from class ...
print(smartphone.powerOn())  # Implementation from class ...
print(smartphone.powerOff())  # Implementation from class ...
