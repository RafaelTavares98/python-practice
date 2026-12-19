# Question: Total (easy)
# Result: passed in 11 s, 1 runs, 1 submits
# Date: 2026-12-19T04:04:58.771Z

def total(nums: list[int]) -> int:
    total = 0
    for num in nums:
        total += num
    return total


# do not modify below this line
print(total([1, 2, 3]))
print(total([10, -3]))
