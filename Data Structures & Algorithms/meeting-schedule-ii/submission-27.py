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
        #sort them by start time
        #make a heap by end time
        #if the lowest end time does not work for the new interval then
        #none of the other ones will either

        intervals = sorted(intervals, key = lambda x : x.start)
        import heapq
        heap = []
        heapq.heapify(heap)
        heapq.heappush(heap, (intervals[0].end))


        for i in intervals[1:]:
            start = i.start
            end = i.end

            next_slot = heap[0]
            if start < next_slot:
                heapq.heappush(heap,  end)

            else:
                inter = heapq.heappop(heap)
                heapq.heappush(heap, (max(end,inter)))
        
        return len(heap)
                

            



       

    
        