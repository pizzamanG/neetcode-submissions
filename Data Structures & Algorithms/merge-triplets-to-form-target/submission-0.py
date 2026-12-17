class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:

        t_0 = False
        t_1 = False
        t_2 = False

        for a,b,c in triplets:
            if a <= target[0] and b<= target[1] and c<= target[2]:

               
                if a == target[0]:
                    t_0 = True
                if b == target[1]:
                    t_1 = True
                if c == target[2]:
                    t_2 = True
        

        if (t_0 == True and t_1 == True and t_2 == True):
            return True
        
        return False



            

        