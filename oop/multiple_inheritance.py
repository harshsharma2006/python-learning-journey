"""
MULTIPLE INHERITANCE
"""

class Animal:
    def show(self):
        print("I am Animal")

class Human:
    def hello(self):
        print("I am Human")

class Robot(Animal, Human):
    pass

obj = Robot()
obj.show()
obj.hello()