import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        minK, maxK = float("inf"), max(piles)
        l,r = 1,maxK

        while l <= r:
            k = (l+r)//2
            hours = 0
            for pile in piles:
                hours += math.ceil(pile/k)
            if hours<= h:
                minK = min(k,minK)
                # try a smaller rate
                r = k-1
            elif hours > h:
                # need a larger rate 
                l = k+1
            else:
                # try a smaller rate
                r = k-1

        return minK

