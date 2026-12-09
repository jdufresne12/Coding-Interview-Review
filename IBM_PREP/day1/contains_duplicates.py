class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = dict.fromkeys(nums, 0)

        for num in nums:
            if seen[num] == 1:
                return True
            seen[num] = 1
        
        return False

if __name__ == "__main__":
    sol = Solution()

    nums = [1,2,3,1]
    print(sol.containsDuplicate(nums))