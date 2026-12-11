class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []

        for i in range(len(intervals)):
            # new interval is before the current interval
            # just insert it before current interval
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:]
            # if new interval goes after the current interval
            # we don't add new interval now, just append current interval
            elif newInterval[0] > intervals[i][1]:
                res.append(intervals[i])
            else:
                # new interval is overlaping with current interval
                # min of left value of interval, max of right val
                newInterval = [min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]

        """
        The loop only places newInterval in one situation: the first branch, when it finds an interval that sits entirely after it. That branch returns immediately. So if the loop finishes without returning, newInterval was never added to res, and the final line adds it.

        Think of newInterval as something you carry while walking down the list:
        """
        res.append(newInterval)

        return res