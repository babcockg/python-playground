import time


def connect() -> str:
    print("Connecting to database")
    time.sleep(3)
    print("Successfully connected")
    return "Connected"


if __name__ == "__main__":
    print(f"Status = {connect()}")
    items: list[int] = ['a', 1, 2, 3, 4, 4.7]
    print(f"Items: {items}")
