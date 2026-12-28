class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        freqs = {}
        for task in tasks:
            freqs.setdefault(task, 0)
            freqs[task] +=1
        
        import heapq
        from collections import deque

        h = [(-freqs[task], task) for task in freqs.keys()]
    
        heapq.heapify(h)
        q = deque()

        time = 0
        while h or q :
            time +=1
            if q and q[0][0] <= time:
    
                available, task, remaining = q.popleft()

                if remaining <0:
                    heapq.heappush(h, (remaining, task) )
            
            if h:
                remaining, task = heapq.heappop(h)
                remaining +=1
                if remaining <0:
                    q.append((time+n+1, task, remaining))
           
        
        return time

                
                


                
                
            
                 
            


           






        










        