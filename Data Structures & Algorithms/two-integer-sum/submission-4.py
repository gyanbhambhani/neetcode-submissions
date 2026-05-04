class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hsh = {}
        for i,num in enumerate(nums):
            res = target - num
            if res in hsh:
                return [hsh[res], i]
            else:
                hsh[num] = i
                