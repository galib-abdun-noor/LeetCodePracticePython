class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums)

        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i]-1] != nums[i]:
                spot = nums[i] - 1
                nums[i], nums[spot] = nums[spot], nums[i]

        for j in range(n):
            if j != nums[j]-1:
                return j+1

        return nums[n-1]+1

if __name__ == "__main__":
    sol = Solution()
    nums = [1,2,0]
    nums2 = [3,4,-1,1]
    print(sol.firstMissingPositive(nums2))