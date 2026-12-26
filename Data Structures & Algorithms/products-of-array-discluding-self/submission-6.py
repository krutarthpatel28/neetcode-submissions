class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)
        output_array = [1] * length

        # Prefix products
        for i in range(1, length):
            output_array[i] = output_array[i-1] * nums[i-1]

        # Postfix products
        running_prod = 1
        for i in range(length-1, -1, -1):
            output_array[i] *= running_prod
            running_prod *= nums[i]

        return output_array