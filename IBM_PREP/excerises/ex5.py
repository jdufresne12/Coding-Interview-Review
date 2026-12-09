def remove_duplicates(nums: list[int]) -> list[int]:
    return list(dict.fromkeys(nums))

print(remove_duplicates([4, 2, 4, 3, 2, 1]))
# [4, 2, 3, 1]

print(remove_duplicates([1, 1, 1, 1]))
# [1]

print(remove_duplicates([]))
# []