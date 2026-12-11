class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total_sum = sum(nums)
        left_sum = 0

        for i in range(len(nums)):
            right_sum = total_sum - left_sum - nums[i]

            if left_sum == right_sum:
                return i
            
            left_sum += nums[i]

        return -1

if __name__ == "__main__":
    sol = Solution()

    nums = [1,7,3,6,5,6]
    print(f"{sol.pivotIndex(nums)} \n")     # Output: 3

    nums = [1,2,3]
    print(f"{sol.pivotIndex(nums)} \n")     # Output: -1

    nums = [2,1,-1]
    print(f"{sol.pivotIndex(nums)} \n")     # Output: 0