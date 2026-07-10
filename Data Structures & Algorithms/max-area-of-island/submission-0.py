class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        from collections import deque
        q = deque()

        l, b = len(grid[0]), len(grid)
        max_area = 0

        def dfs(x,y,max_area):
            q.append((x,y))
            grid[x][y] = 0
            area = 1
            directions = [(1,0), (0,1), (-1,0), (0,-1)]

            while q:
                x, y = q.pop()
                for dx, dy in directions:
                    x1, y1 = x+dx, y+dy
                    if -1<x1<b and -1<y1<l and grid[x1][y1]:
                        q.append((x1,y1))
                        area += 1
                        grid[x1][y1] = 0
            max_area = max(max_area, area)
            return max_area

        for i in range(b):
            for j in range(l):
                if grid[i][j]:
                    max_area = dfs(i,j, max_area)

        return max_area
        