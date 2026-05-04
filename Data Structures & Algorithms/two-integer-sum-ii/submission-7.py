class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers)
        for i in range(len(numbers)):
            if numbers[l] + numbers[r-1] > target:
                r -= 1
            elif numbers[l] + numbers[r-1] < target:
                l +=1
            else:
                return [l+1,r]
        return [l+1, r]