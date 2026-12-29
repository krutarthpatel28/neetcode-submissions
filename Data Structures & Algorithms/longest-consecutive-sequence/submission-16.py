class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums = sorted(set(nums))
        current_sequence = 1
        max_sequence = 1
        for i in range(1, len(nums)):
            if nums[i] == 1 + nums[i-1]:
                current_sequence += 1
            else:
                current_sequence = 1
            max_sequence = max(max_sequence, current_sequence)
        return max_sequence