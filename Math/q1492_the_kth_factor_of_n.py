class Solution:
    def kthFactor(self, n: int, k: int) -> int:
        factors = []
        for i in range(1, n+1):
            if n%i == 0:
                factors.append(i)

        if k <= len(factors):
            return factors[k-1]

        return -1

if __name__ == "__main__":
    sol = Solution()
    n = 4
    k = 4
    print(sol.kthFactor(n,k))