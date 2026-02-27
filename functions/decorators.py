"""
DECORATOR EXAMPLE
"""

def decorate(func):
    def wrapper(*args, **kwargs):
        print("Before function execution")
        func(*args, **kwargs)
        print("After function execution")
    return wrapper

@decorate
def addition(a, b):
    print("Result:", a + b)

addition(5, 10)