class Solution:
    def getSum(self, a, b):
        # 32-bit mask
        MASK = 0xFFFFFFFF
        MAX_INT = 0x7FFFFFFF

        while b != 0:
            # sum without carry
            temp = (a ^ b) & MASK
            # carry
            b = ((a & b) << 1) & MASK
            a = temp

        # if a is negative in 32-bit signed integer
        return a if a <= MAX_INT else ~(a ^ MASK)


s = Solution()
print(s.getSum(1, 2))   # 3
print(s.getSum(2, 3))   # 5
print(s.getSum(-2, 3))  # 1
print(s.getSum(-5, -7)) # -12


