class Solution:
    def countPrimes(self, n):
        if n <= 2:
            return 0

        is_prime = [True] * n
        is_prime[0] = is_prime[1] = False

        for i in range(2, int(n ** 0.5) + 1):
            if is_prime[i]:
                # Mark multiples of i starting from i*i
                for j in range(i * i, n, i):
                    is_prime[j] = False

        # Count primes
        return sum(is_prime)


solu = Solution()
print(solu.countPrimes(100))
print(solu.countPrimes(101))