class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        
        l, b = len(grid[0]), len(grid)
        from collections import deque

        rotten = deque()
        fresh_count = 0

        for i in range(b):
            for j in range(l):
                if grid[i][j] == 2:
                    rotten.append((i,j))
                elif grid[i][j] == 1:
                    fresh_count += 1
        
        if not rotten:
            if fresh_count > 0:
                return -1
            else:
                return 0

        min_count = 0
        
        while rotten and fresh_count>0:
            min_count += 1
            directions = [(1,0), (0,1), (-1,0), (0,-1)]

            for _ in range(len(rotten)):
                x,y = rotten.popleft()
            
                for dx, dy in directions:
                    x1, y1 = x+dx, y+dy
                    if -1<x1<b and -1<y1<l and grid[x1][y1]==1:
                        rotten.append((x1,y1))
                        grid[x1][y1] = 2
                        fresh_count -=1
        
        if fresh_count>0:
            return -1
        return min_count



        