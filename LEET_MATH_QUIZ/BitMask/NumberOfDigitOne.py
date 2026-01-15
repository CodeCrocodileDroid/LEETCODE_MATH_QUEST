class Solution(object):
    def countDigitOne(self, n):
        count = 0
        factor = 1
        while factor <= n:
            higher = n // (factor * 10)
            curr = (n // factor) % 10
            lower = n % factor

            if curr == 0:
                count += higher * factor
            elif curr == 1:
                count += higher * factor + lower + 1
            else:
                count += (higher + 1) * factor

            factor *= 10
        return count

