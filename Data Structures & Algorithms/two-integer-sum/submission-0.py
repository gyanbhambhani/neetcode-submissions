class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hsh = {}
        for i, x in enumerate(nums):
            comp = target - x
            if comp in hsh:
                return [hsh[comp], i]
            hsh[x] = i

