"""
STRONG NUMBER CHECK
"""

n = 145
copy = n
total = 0

while n > 0:
    digit = n % 10
    fact = 1
    for i in range(1, digit+1):
        fact *= i
    total += fact
    n //= 10

if total == copy:
    print("Strong Number")
else:
    print("Not Strong Number")