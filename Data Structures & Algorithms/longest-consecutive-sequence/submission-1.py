class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        maxCount = 0
        for num in nums:
            seen.add(num)

        for num in nums:
            count = 0
            if num-1 not in seen:
                sequenceHead = num
                while sequenceHead in seen:
                    count+=1
                    sequenceHead+=1
            maxCount = max(count,maxCount)
        return maxCount 

