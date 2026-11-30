"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        
        n = len(intervals)
        
        start = [i.start for i in intervals]
        end = [i.end for i in intervals]
        start.sort()
        end.sort()

        ans, count = 0, 0
        s, e = 0, 0

        while s < n:
            if start[s] < end[e]:
                s += 1
                count += 1
            else:
                e += 1
                count -= 1
            ans = max(ans, count)
        
        return ans
