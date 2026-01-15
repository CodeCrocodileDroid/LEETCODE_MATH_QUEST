class Solution:
    def projectionArea(self, grid):
        n = len(grid)

        # Top view: count non-zero cells
        top = sum(1 for i in range(n) for j in range(n) if grid[i][j] > 0)

        # Front view: max in each row
        front = sum(max(row) for row in grid)

        # Side view: max in each column
        side = sum(max(grid[i][j] for i in range(n)) for j in range(n))

        return top + front + side



s = Solution()
print(s.projectionArea([[1,2],[3,4]]))   # 17
print(s.projectionArea([[2]]))           # 5
print(s.projectionArea([[1,0],[0,2]]))   # 8
