class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        pass

if __name__ == "__main__":
    sol = Solution()

    print(sol.lengthOfLongestSubstring(s = "abcabcbb"))
    # Output: 3
    
    print(sol.lengthOfLongestSubstring(s = "bbbbb"))
    # Output: 1

    print(sol.lengthOfLongestSubstring(s = "pwwkew"))
    # Output: 3