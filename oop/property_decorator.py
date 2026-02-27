"""
PROPERTY DECORATOR
"""

class Animal:

    @property
    def greet(self):
        return "Hello from property method"

obj = Animal()
print(obj.greet)