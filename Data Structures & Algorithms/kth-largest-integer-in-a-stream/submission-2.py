class KthLargest:

    def __init__(self, k: int, nums: List[int]):

        self.k = k

        import heapq
        self.q = nums
        heapq.heapify(self.q)

        while len(self.q) > k:
            heapq.heappop(self.q)
       
      

    def add(self, val: int) -> int:

        heapq.heappush(self.q, val)

        if len(self.q) > self.k:
            heapq.heappop(self.q)
        
        return self.q[0]


        

        
        
            
     
       
        return v



        
        
        

        
