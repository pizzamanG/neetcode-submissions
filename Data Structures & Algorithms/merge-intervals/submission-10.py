class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals ,key = lambda x : x[0])



        new_start = intervals[0][0]
        new_end = intervals[0][1]

        new = []

        for i in intervals[1:]:

            start = i[0]
            end = i[1]

            

            if start > new_end:
                new.append([new_start, new_end])
                new_start, new_end = start, end

            elif start <= new_end:
                new_end = max(end,new_end)
        
        new.append([new_start, new_end])

        return new

        