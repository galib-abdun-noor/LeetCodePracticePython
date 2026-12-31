class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        start = nums[0]
        max = nums[0]
        for i in range(1, len(nums)):
            num = nums[i]
            if start + num > num:
                start = start + num
            else:
                start = num

            if start > max:
                max = start
        return max

if __name__ == "__main__":
    sol = Solution()
    nums = [-2,1,-3,4,-1,2,1,-5,4]
    print(sol.maxSubArray(nums))
