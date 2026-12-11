class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        seen = dict()
        ans = list()

        for num in nums:
            seen[num] = seen.get(num, 0) + 1

        bucket = [[] for _ in range(len(nums) + 1)]

        for num, freq in seen.items():
            bucket[freq].append(num)

        for i in range(len(nums), -1, -1):
            if not bucket[i]: continue

            ans.extend(bucket[i])

            if len(ans) == k: break
        
        return ans

    # # ____________ Initial Approach ____________
    # def topKFrequent(self, nums: list[int], k: int) -> list[int]:
    #     seen = dict()

    #     for num in nums:
    #         seen[num] = seen.get(num, 0) + 1

    #     sorted_seen = sorted(seen.items(), key= lambda item: item[1], reverse=True)

    #     return [item[0] for item in sorted_seen[:k]]

if __name__ == "__main__":
    sol = Solution()

    nums = [1, 1, 1, 2, 2, 3]
    k = 2
    print(f"{sol.topKFrequent(nums, k)}\n")
    # Output: [1,2]

    nums = [1]
    k = 1
    print(f"{sol.topKFrequent(nums, k)}\n")
    # Output: [1]

    nums = [1,2,1,2,1,2,3,1,3,2]
    k = 2
    print(f"{sol.topKFrequent(nums, k)}\n")
    # Output: [1,2]