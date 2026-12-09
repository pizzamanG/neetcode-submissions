class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def finder(amount):
                     
            if amount ==0:
                return 0

            if amount < 0:
                return float('inf')

            if amount in memo:
                return memo[amount]
   
              
              
            best = float('inf')


            for coin in coins:
                subtotal = (amount - coin)
                best = min(1 + finder(subtotal), best)
            
            memo[amount] = best
            return best


        
        return finder(amount) if finder(amount) != float('inf') else -1
            

            
            
        
    
        



               




        