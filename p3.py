import time

class Fruit:
    def __init__(self, fruit: str):
        self.fruit = fruit

    def __repr__(self):
        return f"(__repr__) This fruit is an {self.fruit}"

    def __str__(self):
        return f"(__str__) This fruit is an {self.fruit}"

class Looper():
    def __init__(self, counter):
        self._counter = counter

    def loop(self):
        t1 = time.perf_counter()
        for _ in range(self._counter):
            pass
        t2 = time.perf_counter()
        print(f"{t2 - t1:.4f} seconds for {self._counter:,} loops")

def main():
    print("main")
    fruit: Fruit = Fruit("apple")
    print(fruit)
    lp = Looper(100_000_000)
    lp.loop()

if __name__ == '__main__':
    main()