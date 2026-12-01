class Solution:
    def rob(self, nums: List[int]) -> int:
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
