class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        before = []
        during = []
        after = []



        new_start, new_end = newInterval


        for i in intervals:
            start, end = i
            if end <new_start:
                before.append(i)
            
            elif start > new_end:
                after.append(i)

            else:
                new_start = min(start,new_start)
                new_end = max(end, new_end)
        
        return before + [[new_start, new_end]] + after

            
            
       
            
            

            
            
            


           



        