class Solution:
    def trap(self, height: List[int]) -> int:
        i, j = 0, len(height)-1
        left_max, right_max = height[i], height[j]
        total_water = 0
        while i<j:
            if left_max < right_max:
                i += 1
                left_max = max(left_max, height[i])
                total_water += left_max - height[i]
            else:
                j -= 1
                right_max = max(right_max, height[j])
                total_water += right_max - height[j]

        return total_water        
