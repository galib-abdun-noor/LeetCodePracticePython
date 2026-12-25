class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        limit = len(nums)
        for i in range(limit):
            while 0 <= nums[i] < limit and i != nums[i]:
                spot = nums[i]
                nums[i], nums[spot] = nums[spot], nums[i]
        j = 0
        while j < limit:
            if nums[j] != j:
                return j
            j += 1

        return nums[limit-1] + 1

if __name__ == "__main__":
    sol = Solution()
    nums = [9,6,4,2,3,5,7,0,1]
    nums2 = [1]
    nums3 = [1,2]
    print(sol.missingNumber(nums))
