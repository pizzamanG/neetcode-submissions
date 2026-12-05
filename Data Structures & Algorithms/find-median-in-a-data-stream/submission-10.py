class MedianFinder:

    def __init__(self):

        import heapq
        self.right_heap = []
        self.left_heap = []




    def addNum(self, num: int) -> None:

        if not self.left_heap or num <= -self.left_heap[0]:
            heapq.heappush(self.left_heap, -num)

        else:
            heapq.heappush(self.right_heap, num)

        
        if len(self.left_heap) > (len(self.right_heap) + 1):
            heapq.heappush(self.right_heap,  -heapq.heappop(self.left_heap))

        elif len(self.right_heap) > (len(self.left_heap) + 1):
            heapq.heappush(self.left_heap,  -heapq.heappop(self.right_heap))


    def findMedian(self) -> float:

        if len(self.right_heap) == len(self.left_heap):
            return (self.right_heap[0] + -self.left_heap[0]) /2

        
        elif len(self.left_heap) > len(self.right_heap):
            return -self.left_heap[0]
        
        return self.right_heap[0]

    
  
     




