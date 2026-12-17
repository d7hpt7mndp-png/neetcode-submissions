"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])

        res, count = 0, 0
        s, e = 0, 0

        # Stop once every start has been processed. The remaining events are all ends, which only lower count, so the maximum can't change.
        while s < len(intervals):
            # The next event is a start: a meeting begins before the earliest running meeting ends, so one more room is in use.
            if start[s] < end[e]:
                s += 1
                count += 1
            # The next event is an end, so a room frees up. A tie (start == end) lands here too, so the end is processed first. A meeting starting at 10 can reuse the room of one ending at 10.
            else:
                e += 1
                count -= 1
            # Record the peak.
            res = max(res, count)

        return res