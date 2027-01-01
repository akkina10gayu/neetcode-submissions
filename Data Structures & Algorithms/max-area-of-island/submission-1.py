from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        q = deque()
        max_area = 0
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        r, c = len(grid), len(grid[0])

        def dfs(x,y):
            q.append((x,y))
            grid[x][y] = 0
            area = 0
            while q:
                area += 1
                x, y = q.pop()
                for d_x, d_y in directions:
                    x_new = x + d_x
                    y_new = y + d_y
                    if -1<x_new<r and -1<y_new<c and grid[x_new][y_new]==1:
                        grid[x_new][y_new] = 0
                        q.append((x_new, y_new))
            
            return area
        
        for i in range(r):
            for j in range(c):
                if grid[i][j]:
                    area = dfs(i, j)
                    max_area = max(max_area, area)
        
        return max_area