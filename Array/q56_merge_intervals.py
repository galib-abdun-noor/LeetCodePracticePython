class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        length = len(intervals)
        result = []
        intervals.sort()
        cur_start = intervals[0][0]
        cur_end = intervals[0][1]

        for i in range(1,length):
            next_start = intervals[i][0]
            next_end = intervals[i][1]

            if cur_end >= next_start:
                if next_end > cur_end:
                    cur_end = next_end
            else:
                result.append([cur_start,cur_end])
                cur_start = next_start
                cur_end = next_end

        result.append([cur_start,cur_end])

        return result

if __name__ == "__main__":
    sol = Solution()
    intervals = [[1,3],[2,6],[8,10],[15,18]]
    intervals2 = [[1,3]]
    intervals3 = [[1,4],[5,6]]
    print(sol.merge(intervals))