class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0
        i,j = 0, len(heights)-1
        while i < j:
            width = j - i
            height = min(heights[i], heights[j])
            area = width * height 
            maxArea = max(maxArea, area)
            if heights[i] < heights[j]: 
                i += 1
            else:
                j -=1
        return maxArea