class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        max_length = 0
        left = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])
            max_length = max(max_length, right - left + 1)

        return max_length

if __name__ == "__main__":
    sol = Solution()

    print(sol.lengthOfLongestSubstring(s = "abcabcbb"))
    # Output: 3
    
    print(sol.lengthOfLongestSubstring(s = "bbbbb"))
    # Output: 1

    print(sol.lengthOfLongestSubstring(s = "pwwkew"))
    # Output: 3