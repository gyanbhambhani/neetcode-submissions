class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]
        def helper(arr):
            memo = {}
            def dp(i):
                if i in memo:
                    return memo[i]
                if i >= len(arr):
                    return 0
                else:
                    take = arr[i] + dp(i+2)
                    skip = dp(i+1)
                memo[i] =  max(take,skip)
                return memo[i]
            return dp(0)
        
        return max(helper(nums[:-1]), helper(nums[1:]))