# Question: Is it there (easy)
# Result: passed in 147 s, 1 runs, 1 submits
# Date: 2026-12-22T20:35:43.148Z

# def has_letter
def has_letter(text: str, letter: str) -> bool:
    return letter in text


# do not modify below this line
print(has_letter("banana", "n"))
print(has_letter("banana", "x"))
