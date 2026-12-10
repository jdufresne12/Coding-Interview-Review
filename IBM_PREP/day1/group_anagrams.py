class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}

        for str in strs:
            sorted_str = "".join(sorted(str))

            if sorted_str not in groups:
                groups[sorted_str] = []

            groups[sorted_str].append(str)

        return list(groups.values())

if __name__ == "__main__":
    sol = Solution()

    print(sol.groupAnagrams(["eat","tea","tan","ate","nat","bat"]))
    # Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

    print(sol.groupAnagrams([""]))
    # Output: [[""]]

    print(sol.groupAnagrams(["a"]))
    # Output: [["a"]]