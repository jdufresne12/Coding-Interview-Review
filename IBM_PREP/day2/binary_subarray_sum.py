class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        seen = {0: 1}
        count = 0
        curr_sum = 0

        print(f"INIT SEEN: {seen}")

        for num in nums:
            curr_sum += num

            needed = curr_sum - goal

            count += seen.get(needed, 0)

            print(seen)

            seen[curr_sum] = seen.get(curr_sum, 0) + 1

        return count

if __name__ == "__main__":
    sol = Solution()

    nums = [1,0,1,0,1]
    goal = 2
    print(f"{sol.numSubarraysWithSum(nums, goal)} \n")  # Output: 4


    nums = [0,0,0,0,0]
    goal = 0
    print(f"{sol.numSubarraysWithSum(nums, goal)} ")    # Output: 15

