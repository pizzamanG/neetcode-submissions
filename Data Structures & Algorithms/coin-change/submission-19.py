class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        memo = {0:0}
        def finder(amount):
            nonlocal coins
            if amount in memo:
                return memo[amount]

            
            best = float('inf')
            for coin in coins:
                new_amount = (amount - coin)
             
                if new_amount <0:
                    continue
                    
                
                if new_amount == 0:
                    best = 1
                
                else:
                    best = min(best,  1 + finder(new_amount))
                
            
            memo[amount] = best
            return best


         
            
        
        res = finder(amount)
        if res == float('inf'):
            return -1
        return  res
        