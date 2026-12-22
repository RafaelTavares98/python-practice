# Question: Even or odd (easy)
# Result: passed in 381 s, 2 runs, 1 submits
# Date: 2026-12-22T00:12:02.176Z

# def parity
def parity(n: int) -> str:
    if n % 2 == 0:
        return "even"
    return "odd"


# do not modify below this line
print(parity(4))
print(parity(7))
print(parity(0))
print(parity(-3))
