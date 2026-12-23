# Question: Character counts (medium)
# Result: passed in 1052 s, 4 runs, 1 submits
# Date: 2026-12-23T19:17:48.674Z

# def char_counts
def char_counts(text: str) -> dict[str:int]:
    result = dict.fromkeys(text, 0)
    for char in text:
        if char in result:
            result[char] += 1
    return result
    
            


# do not modify below this line
print(char_counts("banana"))
print(char_counts("hello"))
