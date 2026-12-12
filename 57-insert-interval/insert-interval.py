class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        res = []
        
        for i, interval in enumerate(intervals):
            # Case 1: current interval is completely before newInterval
            if interval[1] < newInterval[0]:
                res.append(interval)
            # Case 3: current interval is completely after newInterval
            elif interval[0] > newInterval[1]:
                res.append(newInterval)
                return res + intervals[i:]
            # Case 2: intervals overlap -> expand newInterval
            else:
                newInterval[0] = min(newInterval[0], interval[0])
                newInterval[1] = max(newInterval[1], interval[1])
        
        res.append(newInterval)
        return res