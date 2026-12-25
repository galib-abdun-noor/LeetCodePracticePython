class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        d = {}
        s = set()
        for i in range(len(arr)):
            if d.__contains__(arr[i]):
                d[arr[i]] = d[arr[i]] + 1
            else:
                d[arr[i]] = 1
        for j in d:
            if d[j] not in s:
                s.add(d[j])
            else:
                return False
        return True

if __name__ == "__main__":
    sol = Solution()
    arr = [1,2,2,1,1,3]
    arr2 = [1,2]
    print(sol.uniqueOccurrences(arr2))
