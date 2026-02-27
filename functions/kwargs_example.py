"""
KWARGS EXAMPLE
"""

def information(**kwargs):
    print("Your information:")
    for key, value in kwargs.items():
        print(f"{key} : {value}")

information(name="Harsh", age=19, branch="Data Science")