class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        num = 0
        i = 0
        while k > 0 and i in range(len(arr)):
            if arr[i] != num+1:
                k -= 1
            else:
                i += 1
            num += 1

        return num+k

if __name__ == "__main__":
    sol = Solution()
    arr = [2,3,4,7,11]
    arr2 = [1,2]
    print(sol.findKthPositive(arr2, 1))


