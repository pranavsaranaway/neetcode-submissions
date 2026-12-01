class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        stor = {}
        for i, n in enumerate(nums):
            difference = target - n
            if difference in stor:
                return [stor[difference],i]
            
            stor[n] = i
             

