class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1] * n
        postfix = [1] * n
        
        product = 1
        for i in range(n):
            product *= nums[i]
            prefix[i] = product
            
        product = 1 
        for i in range(n - 1, -1, -1):
            product *= nums[i]
            postfix[i] = product  
        for i in range(n):
            if i == 0:
                nums[i] = postfix[i + 1]
            elif i == n - 1:     
                nums[i] = prefix[i - 1]
            else:
                nums[i] = prefix[i - 1] * postfix[i + 1]  
        return nums
