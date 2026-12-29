class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        i = m - 1
        j = n - 1
        entry = m + n - 1

        while j >= 0:
            if i>=0 and nums1[i] > nums2[j]:
                nums1[entry] = nums1[i]
                i -= 1
            else:
                nums1[entry] = nums2[j]
                j -= 1
            entry -= 1

if __name__ == "__main__":
    sol = Solution()
    # nums1 = [1,2,3,0,0,0]
    # m = 3
    # nums2 = [2,5,6]
    # n = 3
    # sol.merge(nums1,m,nums2,n)
    # print(nums1)

    nums11 = [2,0]
    m1 = 1
    nums12 = [1]
    n1 = 1
    sol.merge(nums11,m1,nums12,n1)
    print(nums11)