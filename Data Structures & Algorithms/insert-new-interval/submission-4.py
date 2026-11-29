class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        results = []
        i = 0 

        start = newInterval[0]
        end = newInterval[1]
        n = len(intervals)

        while i <n and intervals[i][1] < start:
            results.append(intervals[i])
            i +=1
        
        while i<n and intervals[i][0] <= end:
            start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])
            i +=1
        
        
        results.append([start,end])
        while i< n:
            results.append(intervals[i])
            i+=1
        
        return results
        
               
       



        