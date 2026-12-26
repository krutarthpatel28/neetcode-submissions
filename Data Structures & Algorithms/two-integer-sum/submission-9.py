class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}
        for index,i in enumerate(nums):
            hashMap[i] = index
        for index, i in enumerate(nums):
            complement = target - i
            if (complement in hashMap) and (hashMap[complement] != index):
                return [index, hashMap[complement]]
            
