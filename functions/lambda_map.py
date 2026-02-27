"""
LAMBDA & MAP
"""

numbers = [1, 2, 3, 4, 5]

# Lambda
square = lambda x: x**2
print(square(5))

# Map
result = list(map(lambda x: x*2, numbers))
print(result)

# List Comprehension
double = [x*2 for x in numbers]
print(double)