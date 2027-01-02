class Solution:
    def sortColors(self, nums: list[int]) -> None:
        dictionary = dict()

        for i in nums:
            if i not in dictionary:
                dictionary[i] = 1
            else:
                dictionary[i] += 1

        count = 0
        for i in [0,1,2]:
            while i in dictionary:
                if dictionary[i] == 0:
                    dictionary.pop(i)
                else:
                    nums[count] = i
                    dictionary[i] -= 1
                    count += 1

if __name__ == "__main__":
    sol = Solution()
    nums = [2,0,2,1,1,0]
    sol.sortColors(nums)
    print(nums)