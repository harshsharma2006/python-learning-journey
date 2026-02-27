"""
CLASS AND OBJECT
"""

class Animal:
    def __init__(self, name):
        self.name = name

    def show(self):
        print(f"Animal name is {self.name}")

obj = Animal("Lion")
obj.show()