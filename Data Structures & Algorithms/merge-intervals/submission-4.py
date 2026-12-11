class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals = sorted(intervals, key = lambda x : x[0])
        out = set()
        start, end = intervals[0]

        for i in intervals[1:]:
            new_start, new_end = i

            if new_start > end:
                out.add((start,end))
                start, end = new_start,new_end

            if new_start <= end:
                start = min(start, new_start)
                end = max(new_end, end)
            
        out.add((start,end))

        return sorted(list(out))
        
        
            



        