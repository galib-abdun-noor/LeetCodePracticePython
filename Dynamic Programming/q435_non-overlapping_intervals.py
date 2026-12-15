class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        pairs = []
        for start,end in intervals:
            pairs.append([end,start])
        pairs.sort()
        prev_end = pairs[0][0]
        removed = 0
        for i in range(1,len(pairs)):
            end = pairs[i][0]
            start = pairs[i][1]

            if prev_end>start:
                removed += 1
            else:
                prev_end = end
        return removed


if __name__ == "__main__":
    sol = Solution()
    intervals = [[1,2],[2,3],[3,4],[1,3]]
    print(sol.eraseOverlapIntervals(intervals))



