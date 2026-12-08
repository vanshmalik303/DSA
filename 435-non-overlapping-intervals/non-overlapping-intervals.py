class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x:x[1])

        lastEnd = float("-inf")
        count=0
        for start,end in intervals:
            if start<lastEnd:
                count+=1
            else:
                lastEnd = end
        return count