"""
FILE HANDLING OPERATIONS
"""

# Write
with open("demo.txt", "w") as f:
    f.write("Hello Harsh\n")

# Append
with open("demo.txt", "a") as f:
    f.write("Appending new line\n")

# Read
with open("demo.txt", "r") as f:
    content = f.read()
    print(content)