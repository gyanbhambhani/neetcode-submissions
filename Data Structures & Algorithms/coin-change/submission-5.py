class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}
        
        def dp(remaining):
            if remaining == 0:
                return 0
            if remaining < 0:
                return float('inf')
            if remaining in memo:
                return memo[remaining]
            
            memo[remaining] = 1 + min(dp(remaining - coin) for coin in coins)
            return memo[remaining]
        
        result = dp(amount)
        return result if result != float('inf') else -1