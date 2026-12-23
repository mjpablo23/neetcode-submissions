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
            m_end = merged[-1].end
            c_start = inter.start
            if m_end > c_start:
                return False
            else:
                merged.append(inter)
        return True

