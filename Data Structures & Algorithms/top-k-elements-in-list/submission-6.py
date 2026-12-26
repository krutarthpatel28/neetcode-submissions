class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {}
        for num in nums:
            hashMap[num] = hashMap.get(num, 0) + 1

        top_k = sorted(hashMap, key=hashMap.get, reverse=True)[:k]
        return sorted(top_k)