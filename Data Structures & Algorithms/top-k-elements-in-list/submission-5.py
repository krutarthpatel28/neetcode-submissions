class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {}
        for num in nums:
            if num in hashMap:
                hashMap[num] += 1
            else:
                hashMap[num] = 1
        sorted_dict = dict(sorted(hashMap.items(), key=lambda item:item[1], reverse=True))
        top_k_list = list(sorted_dict.keys())[:k] 
        return sorted(top_k_list)