class Solution:
    def isPalindrome(self, x):
        s = str(x)
        return s == s[::-1]




sol=Solution()

print(sol.isPalindrome(123))
print(sol.isPalindrome(121))