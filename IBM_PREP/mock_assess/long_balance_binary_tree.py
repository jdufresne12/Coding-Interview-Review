class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        seen = {0: -1}
        balance = 0
        max_length = 0

        for i, num in enumerate(nums):
            balance += 1 if num == 1 else -1

            if balance in seen:
                max_length = max(max_length, i - seen[balance])
            else:
                seen[balance] = 1

        return max_length

if __name__ == "__main__":
    sol = Solution()

    nums = [0, 1]
    print(f"{sol.findMaxLength(nums)} \n")     # Output: 2

    nums = [0, 1, 0]
    print(f"{sol.findMaxLength(nums)} \n")     # Output: 2

    nums = [0, 0, 1, 0, 0, 0, 1, 1]
    print(f"{sol.findMaxLength(nums)} \n")     # Output: 6

    nums = [1, 1, 1, 1]
    print(f"{sol.findMaxLength(nums)} \n")     # Output: 0

    nums = [0, 1, 1, 0, 1, 0]
    print(f"{sol.findMaxLength(nums)} \n")     # Output: 6

    nums = [1]
    print(f"{sol.findMaxLength(nums)} \n")     # Output: 0