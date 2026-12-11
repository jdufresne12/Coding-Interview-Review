class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        count = 0
        curr_sum = 0
        seen = {0: 1}

        for num in nums:
            curr_sum += num

            needed = curr_sum - k

            count += seen.get(needed, 0)

            seen[curr_sum] = seen.get(curr_sum, 0) + 1

        return count
    
    # # ____________ BRUTE FORCE ____________

    # def subarraySum(self, nums: list[int], k: int) -> int:
    #     count = 0

    #     for i in range(len(nums)):
    #         curr_sum = nums[i]

    #         if curr_sum == k: count += 1

    #         for j in range(i + 1, len(nums), 1):
    #             curr_sum += nums[j]
    #             if curr_sum == k: count += 1
        
    #     return count

if __name__ == "__main__":
    sol = Solution()

    nums = [1,1,1]
    k = 2
    print(f"{sol.subarraySum(nums, k)} \n")     # Output: 2

    nums = [1,2,3]
    k = 3
    print(f"{sol.subarraySum(nums, k)} \n")     # Output: 2

    nums = [1, -1, 0]
    k = 0
    print(f"{sol.subarraySum(nums, k)} \n")     # Output: 3

    nums = [0,0,0]
    k = 0
    print(f"{sol.subarraySum(nums, k)} \n")     # Output: 6