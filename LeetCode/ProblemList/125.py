# 125. Valid Palindrome
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = (''.join(filter(str.isalnum, s))).lower()

        left = 0 
        right = len(s) - 1

        while left < right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            else:
                return False 
            
        return True
    
sol = Solution()
print(sol.isPalindrome("A man, a plan, a canal: Panama"))
print(sol.isPalindrome("race a car"))
print(sol.isPalindrome(" "))