class Solution:
    def smallestRepunitDivByK(self, k):
        rem = 0
        for length in range(1, k + 1):
            rem = (rem * 10 + 1) % k
            if rem == 0:
                return length
        return -1


s = Solution()
print(s.smallestRepunitDivByK(1))  # 1  -> "1"
print(s.smallestRepunitDivByK(2))  # -1 -> no such number
print(s.smallestRepunitDivByK(3))  # 3  -> "111"
print(s.smallestRepunitDivByK(7))  # 6  -> "111111"
