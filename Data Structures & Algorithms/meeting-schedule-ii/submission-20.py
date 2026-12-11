"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""


class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals= sorted(intervals, key = lambda x : x.start)
        import heapq

        if not intervals:
            return 0
       
    
        start, end = intervals[0].start, intervals[0].end

        rooms = [ [end, [(start, end)]] ]
        heapq.heapify(rooms) 

        for i in intervals[1:]:
            new_start, new_end = i.start, i.end

            room = rooms[0]
            end_time = room[0]
            if new_start >= end_time:
                room = heapq.heappop(rooms)
                    
                room[1].append((new_start,new_end))
                room[0] =new_end
                heapq.heappush(rooms, room)



                
                  
                   
               
                  
            else:
                heapq.heappush(rooms, [new_end,  [(new_start,new_end)]])
               
          
       
        
        return len(rooms)
                    
            


        
    

