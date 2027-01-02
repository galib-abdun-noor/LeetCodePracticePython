class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_prof = 0
        cur_buy = prices[0]

        for i in range(1,len(prices)):
            prof = prices[i]-cur_buy
            if prof>max_prof:
                max_prof = prof
            if prices[i] < cur_buy:
                cur_buy = prices[i]

        return max_prof

if __name__ == "__main__":
    sol = Solution()
    nums = [7,1,5,3,6,4]
    print(sol.maxProfit(nums))


