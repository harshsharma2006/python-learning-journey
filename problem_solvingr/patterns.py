"""
STAR PATTERNS
"""

n = 5

# Triangle
for i in range(1, n+1):
    for j in range(i):
        print("*", end=" ")
    print()

print()

# Pyramid
for i in range(1, n+1):
    print(" "*(n-i), end="")
    print("* "*i)