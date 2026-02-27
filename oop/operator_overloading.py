"""
OPERATOR OVERLOADING
"""

class Animal:
    def __init__(self, age):
        self.age = age

    def __add__(self, other):
        return self.age + other.age

    def __str__(self):
        return f"Animal age is {self.age}"

a1 = Animal(10)
a2 = Animal(20)

print(a1 + a2)
print(a1)