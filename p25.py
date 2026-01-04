"""
This is just a test
"""
a: list[int] = [1, 2, 3]
b = a.copy()

a += [4]

print(f"a = {a}")
print(f"b = {b}")