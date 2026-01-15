class Solution:
    def isUgly(self, n):
        if n <= 0:
            return False
        # Divide out factors of 2, 3, and 5
        for p in [2, 3, 5]:
            while n % p == 0:
                n //= p
        return n == 1


s = Solution()
print(s.isUgly(6))   # True (6 = 2 × 3)
print(s.isUgly(1))   # True (special case)
print(s.isUgly(14))  # False (14 has prime factor 7)
print(s.isUgly(0))   # False
print(s.isUgly(-6))  # False
