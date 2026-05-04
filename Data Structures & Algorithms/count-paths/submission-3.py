class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        def dp(i,j):
            if i == m-1:
                return 1
            if j == n-1:
                return 1
            right = dp(i,j+1)
            down = dp(i+1,j)
            return right+down

        return dp(0,0)

            
