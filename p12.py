from dataclasses import dataclass

@dataclass
class Person:
    name:str
    age:int

    def __post_init__(self):
        if not isinstance(self.name, str):
            raise TypeError("Name must be a string")
        if not isinstance(self.age, int) or self.age < 0:
            raise ValueError("Age must be a non-negative integer")

try:
    bob = Person ('Bob',30)
    tom = Person ('Tom', 30)
    bill = Person(23, 23)
    print(bob)
    print(tom)
except (TypeError, ValueError) as e:
    print(f"Error: {e}")
