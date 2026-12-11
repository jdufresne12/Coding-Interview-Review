class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals = sorted(intervals, key=lambda item: item[0])
        ans = list()

        left = 0
        right = 0
        highest_end = intervals[0][1]

        while right < len(intervals):
            if highest_end >= intervals[right][0]:
                highest_end = max(highest_end, intervals[right][1])
                right += 1
            else: 
                ans.append([intervals[left][0], highest_end])
                highest_end = intervals[right][1]
                left = right

        if left != right:
            ans.append([intervals[left][0], highest_end])

        return ans

if __name__ == "__main__":
    sol = Solution()

    intervals = [[1,3],[2,6],[8,10],[15,18]]
    print(f"{sol.merge(intervals)} \n")         # Output: [[1,6],[8,10],[15,18]]

    intervals = [[1,4],[4,5]]
    print(f"{sol.merge(intervals)} \n")         # Output: [[1,5]]

    intervals = [[1,4],[0,2],[3,5]]
    print(f"{sol.merge(intervals)} \n")         # Output: [[0,5]]

    intervals = [[1,10],[2,3],[4,5]]
    print(f"{sol.merge(intervals)} \n")         # Output: [[1,10]]