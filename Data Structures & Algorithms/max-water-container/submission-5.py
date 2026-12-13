class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        max_cap = 0
        while l < r:
            base = r - l
            height = min(heights[r],heights[l])
            max_cap = max(max_cap,base*height)
            if heights[l] < heights[r]:
                l +=1 
            else:
                r -= 1
        return max_cap