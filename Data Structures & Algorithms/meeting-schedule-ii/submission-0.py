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

        while s < n and e < n:
            while s < n and start[s] < end[e]  :
                s += 1
                count += 1
                ans = max(ans, count)
            
            
            while e < n and s < n and end[e] <= start[s]:
                e += 1
                count -=1
        
        return ans
