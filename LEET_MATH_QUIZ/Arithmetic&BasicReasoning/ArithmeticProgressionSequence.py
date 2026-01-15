class Solution:
    def canMakeArithmeticProgression(self, arr):
        arr.sort()
        diff = arr[1] - arr[0]
        for i in range(2, len(arr)):
            if arr[i] - arr[i-1] != diff:
                return False
        return True


s = Solution()
print(s.canMakeArithmeticProgression([3,5,1]))  # True
print(s.canMakeArithmeticProgression([1,2,4]))  # False
