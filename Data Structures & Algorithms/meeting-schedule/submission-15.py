"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
       
        meets = sorted( intervals, key = lambda x : x.start)

        if not meets:
            return True
        print(meets)
        inter = meets[0]
        start = inter.start
        end = inter.end


        for n in meets[1:]:
            n_start = n.start
            n_end = n.end
            if n_start < end:
                return False

            start = n_start
            end = n_end
        
        return True
