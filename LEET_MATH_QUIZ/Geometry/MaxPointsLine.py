from collections import defaultdict


class Solution:
    def maxPoints(self, points):
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        n = len(points)
        if n <= 2:
            return n

        max_points = 1

        for i in range(n):
            slopes = defaultdict(int)
            same_point = 0
            local_max = 0

            for j in range(i + 1, n):
                dx = points[j][0] - points[i][0]
                dy = points[j][1] - points[i][1]

                if dx == 0 and dy == 0:
                    same_point += 1
                    continue

                g = gcd(dx, dy)
                dx //= g
                dy //= g

                # normalize slope direction
                if dx < 0:
                    dx, dy = -dx, -dy

                slopes[(dy, dx)] += 1
                local_max = max(local_max, slopes[(dy, dx)])

            max_points = max(max_points, local_max + same_point + 1)

        return max_points
