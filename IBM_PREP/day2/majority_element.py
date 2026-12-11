class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        seen = {}

        for num in nums:
            seen[num] = seen.get(num, 0) + 1
        
        for key, value in seen.items():
            if value > len(nums) / 2:
                return key

if __name__ == "__main__":
    sol = Solution()

    nums = [3,2,3]
    print(f"{sol.majorityElement(nums)} \n")    # Output: 3

    nums = [2,2,1,1,1,2,2]
    print(f"{sol.majorityElement(nums)} \n")    # Output: 2