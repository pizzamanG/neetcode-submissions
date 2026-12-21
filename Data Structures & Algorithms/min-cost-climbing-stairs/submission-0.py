class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        cost.append(0)

        prev2 = 0
        prev= 0 



        for i in cost:

            curr = min(i+prev2, i+prev)
            print(curr)
            prev2 = prev
            prev = curr
        
        return curr



        