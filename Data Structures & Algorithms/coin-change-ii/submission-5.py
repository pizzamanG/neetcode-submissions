class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        memo = {}

        def finder(amount, index):

            if (amount, index) in memo:
                return memo[(amount, index)]

            if amount == 0:
                return 1

            total = 0

            for i in range(index, len(coins)):
                coin = coins[i]
                remaining = amount - coin

                if remaining >= 0:
                    total += finder(remaining, i)

            memo[(amount, index)] = total
            return total

        return finder(amount, 0)



        