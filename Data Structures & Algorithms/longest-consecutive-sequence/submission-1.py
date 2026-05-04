class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        best = 0

        for x in s:
            if x-1 not in s:
                length = 0
                curr = x
                while curr in s:
                    length +=1
                    curr +=1
                    best = max(best, length)
        return best
