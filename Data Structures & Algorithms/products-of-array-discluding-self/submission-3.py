class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_array = []
        num = 1
        for i in range(len(nums)):
            num *= nums[i]
            prefix_array.append(num)

        suffix_array = []
        num = 1
        for i in range(len(nums)-1, -1, -1):
            num *= nums[i]
            suffix_array.append(num)
        suffix_array.reverse()
        output_array = []
        for i in range(len(nums)):
            if i == 0:
                output_array.append(suffix_array[i+1])
            elif i == len(nums) - 1:
                output_array.append(prefix_array[i-1])
            else:
                output_array.append(prefix_array[i-1] * suffix_array[i+1])
        return output_array



