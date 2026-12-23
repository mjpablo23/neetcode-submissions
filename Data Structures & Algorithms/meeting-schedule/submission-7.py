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
        intervals.sort(key=lambda x:x.start)
        merged=[intervals[0]]
        for interval in intervals[1:]:
            c_start = interval.start
            c_end = interval.end
            merged_start = merged[-1].start
            merged_end = merged[-1].end
            if c_start < merged_end:
                return False
            else:
                merged.append(interval)
        return True
        