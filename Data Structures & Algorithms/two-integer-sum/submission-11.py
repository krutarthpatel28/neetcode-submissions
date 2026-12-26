class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}
        for index,i in enumerate(nums):
            complement = target - i
            if (complement in hashMap) and (hashMap[complement] != index):
                return [hashMap[complement], index]
            hashMap[i] = index
            
            
