class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
    

    #Sorted, non overlapping (1, 10) (11- 20)

    #UNAFFECTED INTERVALS 


    #intervals that start after the interval ends
    #intervals that end before the new interval starts

    #AFFECTED - end time is after the start of the new one.  start time is before the end of the old one

        new_start = newInterval[0]
        new_end = newInterval[1]

        before = []
        after = []
        for interval in intervals:

            start = interval[0]
            end = interval[1]

            if  (end < new_start):
                before.append([start,end])
                
            elif (start > new_end):
                after.append([start, end])
            
            else:

       
                start, end = interval
                new_start = min(start, new_start)
                new_end = max(end, new_end)

        
        return before + [[new_start, new_end]] + after
        
      

        


        