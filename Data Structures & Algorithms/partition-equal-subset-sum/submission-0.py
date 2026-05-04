class Solution:
    def canPartition(self, nums):
        if sum(nums) % 2 == 1:
            return False
    
        target = sum(nums) // 2
    
        def solve(i, currRem):
            if currRem == 0:
                return True
            if currRem < 0:
                return False
            if i == len(nums):
                return False
        
            take = solve(i+1, currRem - nums[i])
            skip = solve(i+1, currRem)
        
            return take or skip
    
        return solve(0, target)