# Question: Sum up to n (easy)
# Result: passed in 161 s, 2 runs, 1 submits
# Date: 2026-12-19T02:46:24.780Z

def sum_to(n):
    i = 0
    sum = 0
    for i in range(1, n + 1):
        sum += i
    return sum



# do not modify below this line
print(sum_to(4))
print(sum_to(10))
