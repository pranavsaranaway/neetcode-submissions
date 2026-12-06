class Solution:
    def trap(self, height: List[int]) -> int:
        # formula for water at index i: min(height[l], height[r])-hieght[i]
        maxLeft = [height[0]]
        maxRight = [height[-1]]
        minLeftRight = []
        count = 0
        print(height[-1])
        for i in range(1,len(height)):
            maxLeft.append(max(height[i],maxLeft[i-1]))
        for i in range(len(height) - 2, -1, -1):
            maxRight.append(max(height[i], maxRight[-1]))
        maxRight.reverse()
        for i in range(len(height)):
            minLeftRight.append(min(maxLeft[i],maxRight[i]))
        for i in range(len(minLeftRight)):
            res = minLeftRight[i] - height[i]
            if res <= 0:
                count += 0
            else:
                count += res
        return count


            
        