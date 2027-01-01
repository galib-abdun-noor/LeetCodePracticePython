class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        cur_max = nums[0]
        cur_min = nums[0]
        best = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            opt1 = num
            opt2 = cur_max * num
            opt3 = cur_min * num

            cur_max = max(opt1, opt2, opt3)
            cur_min = min(opt1, opt2, opt3)

            if cur_max > best:
                best = cur_max

        return best

if __name__ == "__main__":
    sol = Solution()
    nums = [2,3,-2,4]
    nums2 = [-2,3,-4]
    print(sol.maxProduct(nums2))