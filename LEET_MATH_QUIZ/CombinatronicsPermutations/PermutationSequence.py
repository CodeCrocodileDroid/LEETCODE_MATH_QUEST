class Solution:
    def getPermutation(self, n, k):
        # List of numbers to choose from
        numbers = [str(i) for i in range(1, n + 1)]

        # Pre-calculate factorials
        factorial = [1] * n
        for i in range(1, n):
            factorial[i] = factorial[i - 1] * i

        # Convert k to 0-indexed
        k -= 1

        result = []
        for i in range(n - 1, -1, -1):
            # Find which number to pick
            index = k // factorial[i]
            result.append(numbers[index])

            # Remove used number
            numbers.pop(index)

            # Update k for next iteration
            k %= factorial[i]

        return ''.join(result)


# Instantiate solution
sol = Solution()

# Test 1: n=3, k=1 → first permutation
print(sol.getPermutation(3, 1))  # Expected "123"

# Test 2: n=3, k=2 → second permutation
print(sol.getPermutation(3, 2))  # Expected "132"

# Test 3: n=3, k=3 → third permutation
print(sol.getPermutation(3, 3))  # Expected "213"

# Test 4: n=3, k=6 → last permutation
print(sol.getPermutation(3, 6))  # Expected "321"

# Test 5: n=4, k=9
print(sol.getPermutation(4, 9))  # Expected "2314"

# Test 6: n=1, k=1
print(sol.getPermutation(1, 1))  # Expected "1"

# Test 7: n=2, k=2
print(sol.getPermutation(2, 2))  # Expected "21"


