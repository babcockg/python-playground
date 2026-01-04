from p8 import main


def length_of_last_word(text : str) -> int:
    return len(text.split()[-1])

def main():
    print(length_of_last_word("  fly  me to   the moon   "))

if __name__ == "__main__":
    main()
