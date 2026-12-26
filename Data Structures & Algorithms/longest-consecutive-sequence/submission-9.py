class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        global_sequence = 0
        num_sets = set(nums)
        for num in num_sets:
            if num - 1 not in num_sets:
                current_sequence = 1
                while num+1 in num_sets:
                    current_sequence += 1
                    num += 1
                global_sequence = max(global_sequence, current_sequence)
        return global_sequence