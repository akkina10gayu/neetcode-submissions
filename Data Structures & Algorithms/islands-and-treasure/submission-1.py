class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        l, b = len(grid[0]), len(grid)
        land_count = 0
        min_count = 0
        
        from collections import deque
        treasure = deque()

        for i in range(b):
            for j in range(l):
                if grid[i][j] > 0:
                    land_count += 1
                elif grid[i][j] == 0:
                    treasure.append((i,j))
        
        while treasure and land_count > 0:
            directions = [(1,0), (0,1), (-1,0), (0,-1)]
            min_count += 1

            for _ in range(len(treasure)):
                x, y = treasure.popleft()
                for dx, dy in directions:
                    new_x, new_y = x+dx, y+dy
                    if -1<new_x<b and -1<new_y<l and grid[new_x][new_y] == 2147483647:
                        grid[new_x][new_y] = min_count
                        treasure.append((new_x, new_y))

