# Question: Sign of a number (easy)
# Result: passed in 85 s, 2 runs, 1 submits
# Date: 2026-12-19T03:11:55.527Z

def sign(n):
    if n == 0:
        return "zero"
    elif n < 0:
        return "negative"
    else:
        return "positive"


# do not modify below this line
print(sign(5))
print(sign(-3))
print(sign(0))
print(sign(1))
