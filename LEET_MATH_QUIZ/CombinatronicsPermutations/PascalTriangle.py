class Solution:
    def generate(self, numRows):
        triangle = []
        for i in range(numRows):
            # Start each row with 1s
            row = [1] * (i + 1)
            # Fill in the middle values
            for j in range(1, i):
                row[j] = triangle[i-1][j-1] + triangle[i-1][j]
            triangle.append(row)
        return triangle


sol = Solution()

# Test 1: numRows = 5
print(sol.generate(5))
# Expected: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]

# Test 2: numRows = 1
print(sol.generate(1))
# Expected: [[1]]

# Test 3: numRows = 2
print(sol.generate(2))
# Expected: [[1],[1,1]]

# Test 4: numRows = 3
print(sol.generate(3))
# Expected: [[1],[1,1],[1,2,1]]

# Test 5: numRows = 6
print(sol.generate(6))
# Expected: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1],[1,5,10,10,5,1]]
