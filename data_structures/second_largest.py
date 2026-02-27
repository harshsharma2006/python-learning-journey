"""
SECOND LARGEST ELEMENT
"""

l = [12, 16, 13, 19, 17]

largest = l[0]
second = l[0]

for i in l:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i

print("Second Largest:", second)
