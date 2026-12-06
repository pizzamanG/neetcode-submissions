class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

     



        intervals = sorted(intervals, key = lambda x : x[1])

        
        start = intervals[0][0]
        end = intervals[0][1]

        count = 0


        for interval in intervals[1:]:

            new_start = interval[0]
            new_end = interval[1]

            if new_start < end:
                count +=1

            elif new_start >=end:
                start = new_start
                end = new_end

           

        return count
        
        
            

            




        