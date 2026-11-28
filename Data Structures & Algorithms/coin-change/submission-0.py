class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        array = [float('inf')] * (amount+1)
        array[-1] = 0
        print(len(array))

      
        for i in range(amount,-1, -1):
            for coin in coins:
                slot = (i - coin)
                if slot >=0:
                    array[slot] = min(array[slot], 1 + array[i])

        if array[0] == float('inf'):
            return -1
        return array[0]



        