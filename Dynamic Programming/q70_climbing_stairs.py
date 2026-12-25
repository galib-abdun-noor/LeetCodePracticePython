class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        first = 1
        second = 2

        for i in range(3,n+1):
            result = first + second
            first = second
            second = result

        return second

if __name__ == "__main__":
    sol = Solution()
    print(sol.climbStairs(5))
