"""
CHECK IF LIST IS SORTED
"""

a = [12, 13, 18, 15, 16]

for i in range(len(a) - 1):
    if a[i] > a[i+1]:
        print("List is NOT sorted")
        break
else:
    print("List is sorted")