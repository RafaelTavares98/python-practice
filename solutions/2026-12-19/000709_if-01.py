# Question: Even or odd (easy)
# Result: passed in 177 s, 7 runs, 1 submits
# Date: 2026-12-19T03:07:09.758Z

def parity(n):
    if n % 2 == 0:
        return "even"
    else:
        return "odd"


# do not modify below this line
print(parity(4))
print(parity(7))
print(parity(0))
print(parity(-3))
