from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])
        distance = 0 
        q = deque()
        visited = set()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r,c))
                    visited.add((r,c))
        
        while len(q) > 0:
            x,y = q.popleft()
            directions = [[1,0],[-1,0],[0,1],[0,-1]]
            for dr,dc in directions:
                if (x+dr in range(rows) and 
                    y+dc in range(cols) and 
                    grid[x+dr][y+dc] != -1 and
                    (x+dr,y+dc) not in visited):
                    visited.add((x+dr,y+dc))
                    q.append((x+dr,y+dc))
                    grid[x+dr][y+dc] = grid[x][y]+1
            

