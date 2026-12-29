class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        max_volume = 0
        while left < right:
            height = min(heights[left], heights[right])
            width = right - left
            current_volume = height * width
            max_volume = max(max_volume, current_volume)
            if height == heights[left]:
                left += 1
            else:
                right -= 1
        return max_volume