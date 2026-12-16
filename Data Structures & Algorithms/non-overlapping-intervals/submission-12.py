class Solution:

    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals, key = lambda x : x[1])

        count = 0

        start, end = intervals[0]

        for new_start, new_end in intervals[1:]:

            if new_start < end:

               
                count +=1
            else:
                 start, end = new_start, new_end

            print(new_start, new_end)
    
        return count


        