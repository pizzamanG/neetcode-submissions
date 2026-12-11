class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals = sorted(intervals, key = lambda x : x[0])
        out = []
        start, end = intervals[0]

        for i in intervals[1:]:
            new_start, new_end = i

            if new_start > end:
                out.append((start,end))
                start, end = new_start,new_end

            else:
                
                end = max(new_end, end)
            
        out.append((start,end))

        return out
        
        
            



        