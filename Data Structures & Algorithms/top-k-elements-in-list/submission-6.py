class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        res = []
        for i,n in enumerate(nums):
            if n in seen:
                seen[n] += 1
            else:
                seen[n] = 1
        
        bucket = [[]for _ in range(len(nums)+1)]
        for num, freq in seen.items():
            bucket[freq].append(num)

        for freq in range(len(bucket) - 1, 0, -1):
            for num in bucket[freq]:
                res.append(num)
                if len(res) == k:
                    return res
       
