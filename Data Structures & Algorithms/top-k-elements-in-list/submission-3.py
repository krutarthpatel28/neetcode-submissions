class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_table = {}
        for i in range(len(nums)):
            if nums[i] in hash_table:
                hash_table[nums[i]] += 1
            else:
                hash_table[nums[i]] = 1
        top_k = list(dict(sorted(hash_table.items(), key=lambda item: item[1], reverse=True)[:k]))
            
        return top_k