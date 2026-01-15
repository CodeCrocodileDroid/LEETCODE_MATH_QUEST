class Solution:
    def closestPrimes(self, left, right):
        # Sieve of Eratosthenes up to right
        is_prime = [True] * (right + 1)
        is_prime[0] = is_prime[1] = False
        p = 2
        while p * p <= right:
            if is_prime[p]:
                for multiple in range(p * p, right + 1, p):
                    is_prime[multiple] = False
            p += 1

        # Collect primes in range [left, right]
        primes = [i for i in range(left, right + 1) if is_prime[i]]

        # If fewer than 2 primes, return [-1, -1]
        if len(primes) < 2:
            return [-1, -1]

        # Find closest pair
        best_pair = [primes[0], primes[1]]
        min_diff = primes[1] - primes[0]
        for i in range(1, len(primes)):
            diff = primes[i] - primes[i-1]
            if diff < min_diff:
                min_diff = diff
                best_pair = [primes[i-1], primes[i]]

        return best_pair


s = Solution()
print(s.closestPrimes(10, 19))  # [11, 13]
print(s.closestPrimes(4, 6))    # [-1, -1]
print(s.closestPrimes(2, 20))   # [2, 3]


