"""
SET OPERATIONS
"""

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)

a.add(10)
print("After adding:", a)

a.remove(2)
print("After removing:", a)