class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water = []
        for i in range(len(heights)):
            max_w = 0
            for j in range(i,len(heights)):
                water = (j-i)*(min(heights[i],heights[j]))
                if water > max_w:
                    max_w = water
            max_water.append(max_w)
        
        return max(max_water)