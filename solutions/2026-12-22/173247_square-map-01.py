# Question: Square map (easy)
# Result: passed in 248 s, 1 runs, 1 submits
# Date: 2026-12-22T20:32:47.373Z

# def square_map
def square_map(nums: list[int]) -> dict[int, int]:
    result = dict()
    for num in nums:
        result[num]=num**2
    return result


# do not modify below this line
print(square_map([1, 2, 3]))
print(square_map([4, 0]))
