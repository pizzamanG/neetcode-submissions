class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        from collections import Counter
        c = Counter(hand)

        keys = sorted(c)
        i = 0

        out = []
        while len(keys) != 0:
            res = []

            if len(keys) < groupSize:
                return False

            while i < groupSize -1:
                if (keys[i+1] == keys[i] +1):
                    c[keys[i]] -= 1
                    res.append(keys[i])
                else:
                    return False
                
                i +=1


          
            c[keys[i]] -= 1

            res.append(keys[i])
            
            out.append(res)
            
                
          
            c = +c
            keys = sorted(c)
            i = 0

        
          
        
        return True

            
       



     
