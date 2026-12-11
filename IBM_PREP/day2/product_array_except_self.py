class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        ans = []
        product = 1

        for num in nums:
            ans.append(product)
            product *= num

        product = 1
        for i in range(len(nums) - 1, -1, -1):
            ans[i] *= product
            product *= nums[i]

        return ans

if __name__ == "__main__":
    sol = Solution()

    nums = [1,2,3,4]
    print(sol.productExceptSelf(nums))
    # Output: [120,24,12,8,6]

    # print(sol.productExceptSelf([-1,1,0,-3,3]))
    # Output: [0,0,9,0,0]