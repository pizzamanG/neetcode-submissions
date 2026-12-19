class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:





        def hours(k):
            return sum((p + k - 1) // k for p in piles)


        

        l = 1
        r = max(piles)

        def bin_search(l, r):
            
            if l == r:
                return l

            mid =  l + (r - l) // 2

            if hours(mid) <= h:
                res = bin_search(l, mid)
            else:
                res=  bin_search(mid+1, r)
            
            return res
        
        return bin_search(l, r)


            


            






  


       


        