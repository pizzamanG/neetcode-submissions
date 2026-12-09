class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = [0] + [float('inf')] * amount

        def finder(amount):
            for i in range(1, amount+1):

                for coin in coins:
                    
                    remaining = (i - coin)
                  
                    if remaining >= 0:
                        memo[i] = min(memo[i], 1 + memo[remaining])


            return memo[amount] if memo[amount] != float('inf') else -1
                     
            

        return finder(amount)
            
            
        
    
        



               




        