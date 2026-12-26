class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)
        prefix_array, postfix_array = [nums[0]], [1] * length
        # create prefix array
        for i in range(1,len(nums)):
            prefix_array.append(prefix_array[i-1] * nums[i])

        # create postfix array
        running_prod = 1    
        for i in range(length - 1, -1, -1):
            running_prod *= nums[i]
            postfix_array[i] = running_prod
        
        # combine the logic of postfix, prefix
        output_array = []
        for i in range(length):
            if i == 0:
                output_array.append(postfix_array[i+1])
            elif i == length - 1:
                output_array.append(prefix_array[i-1])
            else:
                output_array.append(prefix_array[i-1] * postfix_array[i+1])
        return output_array