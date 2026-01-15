import math

class Solution:
    def pivotInteger(self, n):
        S = n * (n + 1) // 2
        root = int(math.sqrt(S))   # use sqrt instead of isqrt
        if root * root == S:
            return root
        return -1


s = Solution()
print(s.pivotInteger(8))  # 6
print(s.pivotInteger(1))  # 1
print(s.pivotInteger(4))  # -1
