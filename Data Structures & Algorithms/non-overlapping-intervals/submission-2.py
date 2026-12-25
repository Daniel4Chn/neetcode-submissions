class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[0])
        res = 0
        temp = intervals[0][1]
        for i in range(1, len(intervals)):
            if temp <= intervals[i][0]:
                temp = intervals[i][1]
                continue
            else:
                res+=1
                temp = min(temp, intervals[i][1])
        return res