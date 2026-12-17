class Solution:
    def maxProfit(self, prices: List[int]) -> int:


        #take a coin.
        #iterate over the next coins, that are higher in price.
        #we can sell, or not sell. if we sell. we set the profit on the sell day
        #to the sale price - plus the best price achieved 2 days later
        #as we cannot buy immediately after selling
        #else - we try the next day


        memo = {}


        def finder(i):
       
            if i >= len(prices):
                return 0
            
            if i in memo:
                return memo[i]

            best = 0

            for j in range(i+1, len(prices)):
                if prices[j] > prices[i]:

                    best = max(best, (prices[j]- prices[i] + finder(j+2)))
                else:
                    best = max(best, finder(j))
            
            memo[i] = best
            return best
        
        return finder(0)
            




        