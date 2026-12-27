class MedianFinder:
    from collections import heapq

    def __init__(self):
        self.left = []
        self.right = []
        heapq.heapify(self.left)
        heapq.heapify(self.right)
       
        
    #if number is less than the minimum of the right. it goes in the left
    #if number is greater than the max of the left - it goes in the right

    #we can let the right array have up to 1 more element than the left one 

    

    def addNum(self, num: int) -> None:
        if not self.right:
            heapq.heappush(self.right, num)
        else:
            r = self.right[0]
            if num < r:
                heapq.heappush(self.left,  - num)
            else:
                heapq.heappush(self.right,  num)
            
            if len(self.right) > (len(self.left)) +1:
                heapq.heappush(self.left, -heapq.heappop(self.right))
            if len(self.left) > len(self.right):
                heapq.heappush(self.right, -heapq.heappop(self.left))


        


    def findMedian(self) -> float:

        # if not self.left:
        #     return self.right[0]

        if (len(self.left) + len(self.right)) % 2 ==0:
            # print("cum",  (self.left[0] + self.right[0]) /2 )
            return (-self.left[0] + self.right[0]) /2
        else:
            return self.right[0]
        
        