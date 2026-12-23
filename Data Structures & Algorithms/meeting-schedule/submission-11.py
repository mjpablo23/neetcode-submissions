"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals:
            return True 
        intervals.sort(key = lambda x:x.start)
        merged=[intervals[0]]
        for inter in intervals[1:]:
            if merged[-1].end > inter.start:
                return False
            merged.append(inter)
        return True 