class Solution:
    def selfDividingNumbers(self, left, right):
        def isSelfDividing(num):
            for d in str(num):
                if d == '0' or num % int(d) != 0:
                    return False
            return True

        result = []
        for n in range(left, right + 1):
            if isSelfDividing(n):
                result.append(n)
        return result



s = Solution()
print(s.selfDividingNumbers(1, 22))   # [1,2,3,4,5,6,7,8,9,11,12,15,22]
print(s.selfDividingNumbers(47, 85))  # [48,55,66,77]
