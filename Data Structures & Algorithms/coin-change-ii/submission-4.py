class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins.sort()

        memo = {}
        def dp(i,a):
            if a == amount:
                return 1
            if a > amount:
                return 0
            if i == len(coins):
                return 0
            if (i,a) in memo:
                return memo[(i,a)]
            take = dp(i, a + coins[i])
            skip = dp(i+1, a)
            memo[(i,a)] =  take + skip
            return memo[(i,a)]
        return dp(0,0)
            


