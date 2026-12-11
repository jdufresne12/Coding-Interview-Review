class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = right - left // 2

            if nums[mid] == target:
                return mid
            
            if nums[mid] < target:
                left = mid + 1

            else:
                right = mid - 1
        
        return -1

if __name__ == "__main__":
    sol = Solution()

    print(sol.search([-1,0,3,5,9,12], 9))
    # Output: 4

    print(sol.search([-1,0,3,5,9,12], 2))
    # Output: -1