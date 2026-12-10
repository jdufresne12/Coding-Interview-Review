class Solution:
    def max_subarray(self, nums: list[int], k: int) -> int:
        left = 0
        right = k-1
        max_sum = 0

        for i in range(left, right + 1):
            max_sum += nums[i]

        curr_sum = max_sum
        while right < len(nums) - 1:
            right += 1
            curr_sum -= nums[left]
            curr_sum += nums[right]
            left += 1
            max_sum = max(max_sum, curr_sum)

        return max_sum

if __name__== "__main__":
    sol = Solution()

    nums = [2, 1, 5, 1, 3, 2]
    k = 3
    print(sol.max_subarray(nums, k))
