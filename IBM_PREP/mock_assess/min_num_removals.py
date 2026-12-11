class Solution:
    def minRemovals(self, nums: list[int], k: int) -> int:
        seen = {}
        removal_count = 0

        for num in nums: 
            seen[num] = seen.get(num, 0) + 1

            if seen[num] > k:
                removal_count += 1

        return removal_count

if __name__ == "__main__":
    sol = Solution()

    nums = [1, 1, 1, 2, 2, 3]
    k = 2
    print(f"{sol.minRemovals(nums, k)} \n")     # Output: 1

    nums = [4, 4, 4, 4, 4]
    k = 2
    print(f"{sol.minRemovals(nums, k)} \n")     # Output: 3

    nums = [1, 2, 3, 4]
    k = 1
    print(f"{sol.minRemovals(nums, k)} \n")     # Output: 0

    nums = [-1, -1, 0, 0, 0, 2]
    k = 1
    print(f"{sol.minRemovals(nums, k)} \n")     # Output: 3

    nums = [5, 5, 5, 6, 6, 6]
    k = 1
    print(f"{sol.minRemovals(nums, k)} \n")     # Output: 4
