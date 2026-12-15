class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda i : i[0]) # sort by start value, i is index
        output = [intervals[0]]
        
        for start, end in intervals[1:]:
            lastEnd = output[-1][1] # end value of most recent interval
            if start <= lastEnd:
                output[-1][1] = max(lastEnd, end) # most recent last and current last, e.g. (1, 5), (2, 4), keep 5!
            else:
                output.append([start, end])

        return output
