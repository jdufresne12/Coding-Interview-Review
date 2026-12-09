def find_common(a: list[int], b: list[int]) -> list[int]:
    return sorted(set(a) & set(b))

print(find_common([1, 2, 3, 4], [3, 4, 5, 6]))
# [3, 4]

print(find_common([1, 1, 2], [1, 1, 3]))
# [1]

print(find_common([1, 2], [3, 4]))
# []