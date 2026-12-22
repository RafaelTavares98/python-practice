# Question: Different characters (easy)
# Result: passed in 108 s, 4 runs, 1 submits
# Date: 2026-12-22T20:43:23.852Z

# def count_different
def count_different(text: str) -> int:
    return len(set(text))


# do not modify below this line
print(count_different("banana"))
print(count_different("abc"))
