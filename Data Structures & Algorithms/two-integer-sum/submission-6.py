class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}
        for index,i in enumerate(nums):
            hashMap[i] = index
        for index, i in enumerate(nums):
            wanted_index_number = target - i
            if (wanted_index_number in hashMap) and (hashMap[wanted_index_number] != index):
                return [index, hashMap[wanted_index_number]]
            else:
                continue
