class Solution:
    def hammingWeight(self, n):
        count = 0
        for _ in range(32):
            count += n & 1
            n >>= 1
        return count



