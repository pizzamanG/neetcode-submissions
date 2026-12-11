"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""


class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals = sorted(intervals, key = lambda x :x.start)

        if not intervals:
            return True


        start, end = intervals[0].start, intervals[0].end
        for i in intervals[1:]:
            new_start, new_end = i.start, i.end

            if new_start < end:
                return False
            
            start, end = new_start, new_end
        

        return True

    


        

