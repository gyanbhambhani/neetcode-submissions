class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}
        def dp(remaining):

            if remaining in memo:
                return memo[remaining]
            if remaining == 0:
                return 0
            if remaining < 0:
                return float('inf')
            
            else:
                best = float('inf')
                for coin in coins:
                    result = dp(remaining-coin)
                    if result < best:
                        best = result
                memo[remaining] =  best + 1
                return memo[remaining]
        result = dp(amount)
        return result if result != float('inf') else -1
