class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0

        max_left, max_right = [0] * len(height), [0] * len(height)
        max_height = height[0]

        for i in range(len(height)):
            max_height = max(max_height, height[i])
            max_left[i] = max_height 

        max_height = height[-1]

        for i in range(len(height) - 1, -1, -1):
            max_height = max(max_height, height[i])
            max_right[i] = max_height

        count_trapped_water = 0

        for i in range(len(height)):
            water = min(max_left[i], max_right[i]) - height[i]
            count_trapped_water += max(0, water)

        return count_trapped_water
