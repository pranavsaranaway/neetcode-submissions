class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1: 
            return nums[0]
        return max(self.help(nums[1:]), self.help(nums[:-1]))


    def help(self,nums: List[int]) -> int:
        dp = [0] * (len(nums)+2)
        #dp bottom up
        for i in range(len(nums)-1,-1,-1):
            rob = dp[i+2]+nums[i]
            skip = dp[i+1]
            if rob > skip:
                dp[i] = rob
            else:
                dp[i] = skip
                
        return dp[0]

