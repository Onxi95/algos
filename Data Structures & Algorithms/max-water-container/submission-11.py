class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0; right = len(heights) - 1
        total = 0
        while left < right:
            current_height = min(heights[left], heights[right])
            base = right - left
            current_total = current_height * base
            total = max(total, current_total)
            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1
        
        return total