class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []

        
        cars = list(zip(position,speed))
        cars.sort(reverse=True)

        for pos, spd in cars:
            currTime = (target - pos) / spd

            if not stack:
                stack.append(currTime)
            elif currTime <= stack[-1]:
                continue
            else:
                stack.append(currTime)
        
        return len(stack)

