class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        max_volume = 0
        while left < right:
            height = min(heights[left], heights[right])
            width = right - left
            current_volume = height * width
            max_volume = max(max_volume, current_volume)
            while left < right and heights[left] <= height:
                left += 1
            while left < right and heights[right] <= height:
                right -= 1
        return max_volume