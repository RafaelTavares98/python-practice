# Question: Squares list (easy)
# Result: passed in 86 s, 2 runs, 1 submits
# Date: 2026-12-21T22:52:06.191Z

def squares(n: int) -> list[int]:
    squares = []
    i = 1
    while i <= n:
        squares.append(i ** 2)
        i +=1
    return squares


# do not modify below this line
print(squares(4))
print(squares(1))
