# Question: Low and high (easy)
# Result: passed in 71 s, 2 runs, 1 submits
# Date: 2026-12-23T19:21:53.165Z

# def low_high
def low_high(nums: list[int]) -> list(int):
    return min(nums), max(nums)


# do not modify below this line
print(low_high([3, 1, 5]))
print(low_high([-2, 0]))
