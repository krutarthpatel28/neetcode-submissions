class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        max_sequence = 0

        for num in nums:
            if num - 1 not in nums:
                current_sequence = 1
                current_num = num
                while current_num + 1 in nums:
                    current_sequence += 1
                    current_num += 1
                max_sequence = max(max_sequence, current_sequence)
        return max_sequence