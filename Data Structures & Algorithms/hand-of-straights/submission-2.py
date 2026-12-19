class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        from collections import Counter
        c = Counter(hand)

        
        while c:

            start = min(c)

            for k in range(start, start+ groupSize):
                if c[k] == 0:
                    return False
                
                c[k] -=1
                if c[k] ==0:
                    del c[k]
                
        return True
            
       



     
