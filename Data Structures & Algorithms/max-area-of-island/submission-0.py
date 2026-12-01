class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        rows = len(grid)
        cols = len(grid[0])
        maxArea = 0
        

        def dfs(r,c):
            area = 1
            directions = [[1,0],[-1,0], [0,1],[0,-1]]
            visited.add((r,c))
            for dr,dc in directions:
                if (r + dr in range(rows) and
                    c + dc in range (cols) and 
                    (r+dr,c+dc) not in visited and
                    grid[r+dr][c+dc] == 1):
                    childArea = dfs(r+dr,c+dc)
                    area += childArea
            return area 
                    




        for r in range (rows):
            for c in range (cols):
                if grid[r][c] == 1 and (r,c) not in visited:
                    areaCheck = dfs(r,c)
                    if areaCheck > maxArea:
                        maxArea = areaCheck
        return maxArea
        
