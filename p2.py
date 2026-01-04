
# slice object to reverse order
sli: slice = slice(None, None, -1)
sts: list[int] = [1, 2, 3, 4, 5]
st2: str = "Hello World"

print(sts[sli])
print(st2[sli])
print(sts[sli])

people: tuple[str, ...] = (
    "Alice",
    "Moribund",
    "Satisfied",
    "Probably",
    "Egyptian",
    "Engineer",
)
print(f"people = {people}")
first, *middle, last = people
print(f"first, last -> {first}, {last}")
print(f"middle -> {middle}")
print(f"first, middle, last -> {first}, {middle}, {last}")
