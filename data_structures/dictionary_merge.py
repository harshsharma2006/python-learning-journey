"""
MERGE DICTIONARIES WITH VALUE ADDITION
"""

d1 = {10:100, 20:200, 40:300}
d2 = {40:400, 50:500, 60:600}

for key in d2:
    if key in d1:
        d1[key] += d2[key]
    else:
        d1[key] = d2[key]

print(d1)
