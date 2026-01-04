from collections import Counter

def count_words(text):
    words = text.split()
    word_counts = Counter(words)
    return word_counts

def main():
    text = "This is a sample text. This text is just a sample."
    text = text.replace(".","")
    word_counts = count_words(text)
    print(f"main() {word_counts}")

def main2():
    s1 = "anagram"
    s2 = "margana"
    s1_counter = Counter(s1.upper())
    s2_counter = Counter(s2.upper())
    print(f"main2() {s1_counter == s2_counter}")

def main3():
    s2 = "Yet another sample text. This text is unique."
    word_counts = count_words(s2)
    print(word_counts)

if __name__ == "__main__":
    main()
    main2()
