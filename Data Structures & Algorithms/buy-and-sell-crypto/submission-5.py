class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        best_sell = 0
        best_profit = 0


        for i in prices[::-1]:

            if i > best_sell:
                best_sell = i
            else:
                best_profit = max(best_profit, best_sell - i)
        
        return best_profit


        