class Solution(object):
    def grayCode(self, n):
        res = []
        for i in range(1 << n):  # 0 to 2^n - 1
            res.append(i ^ (i >> 1))
        return res

