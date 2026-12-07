class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        best = 0 
        best_sell = 0

        best_buy = 0
        
        for i in prices[::-1]:
            best_sell = max(best_sell, i)

            if i < best_sell:
                best_buy = max(best_buy, best_sell - i)
        

        return best_buy


        