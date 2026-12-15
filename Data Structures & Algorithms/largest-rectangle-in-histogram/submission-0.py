class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # area of the rectangle: height[i] * (right-left)
        maxArea = 0 
        stack = [] # pair: index, height 

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:  
                #case 1: we have to pop since we cannot extend to the left 
                index,height = stack.pop()
                maxArea = max(maxArea, height * (i-index))
                start = index
            stack.append((start,h))
            # otherwise we know we can keep continuosly extending 
        
        for i,h, in stack: # process the left over heights @ end of stack
            maxArea = max(maxArea, h * (len(heights)- i))

        return maxArea


