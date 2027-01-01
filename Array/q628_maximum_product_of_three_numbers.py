class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        INF = float("inf")
        max1 = max2 = max3 = -INF
        min1 = min2 = INF

        for i in range(len(nums)):
            num = nums[i]

            if num > max1:
                max3 = max2
                max2 = max1
                max1 = num
            elif num > max2:
                max3 = max2
                max2 = num
            elif num > max3:
                max3 = num

            if min1 > num:
                min2 = min1
                min1 = num
            elif min2 > num:
                min2 = num

        return max(max1*max2*max3, min1*min2*max1)

if __name__ == "__main__":
    sol = Solution()
    nums = [1,2,-3]
    nums2 = [1,2,3,4]
    nums3 = [-100,-98,-1,2,3,4]
    nums4 = [9,1,5,6,7,2]
    print(sol.maximumProduct(nums4))
