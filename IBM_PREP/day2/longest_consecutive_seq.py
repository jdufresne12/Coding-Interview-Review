class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        seen = set(nums)
        max_length = 0


        for num in seen:
            if num - 1 not in seen:
                length = 1

                while num + length in seen:
                    length += 1
                
                max_length = max(max_length, length)

        return max_length

if __name__ == "__main__":
    sol = Solution()

    nums = [100,4,200,1,3,2]
    print(f"{sol.longestConsecutive(nums)} \n")     # Output: 4

    nums = [0,3,7,2,5,8,4,6,0,1]
    print(f"{sol.longestConsecutive(nums)} \n")     # Output: 9

    nums = [1,0,1,2]
    print(f"{sol.longestConsecutive(nums)} \n")     # Output: 3