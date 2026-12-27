class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        INF = float("inf")
        fewest = [INF] * (amount + 1)
        fewest[0] = 0

        for a in range(1, amount+1):
            for c in coins:
                if c <= a:
                    option = fewest[a - c] + 1
                    if option < fewest[a]:
                        fewest[a] = option

        if fewest[amount] == INF:
            return -1

        return fewest[amount]

if __name__ == "__main__":
    sol = Solution()
    coins = [1,2,5]
    amount = 11
    coins2 = [2147483647]
    amount2 = 2
    print(sol.coinChange(coins2, amount2))