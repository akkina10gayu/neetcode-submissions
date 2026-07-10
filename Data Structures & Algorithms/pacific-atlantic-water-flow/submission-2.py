class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        b, l = len(heights), len(heights[0])

        from collections import deque
        q = deque()

        atlantic, pacific = set(), set()
        def dfs(x,y, ocean):
            q.append((x,y))
            directions = [(1,0),(0,1),(-1,0),(0,-1)]
            while q:
                x,y = q.pop()
                if (x,y) not in ocean:
                    ocean.add((x,y))
                    for dx, dy in directions:
                        new_x, new_y = x+dx, y+dy
                        if -1<new_x<b and -1<new_y<l and heights[x][y]<=heights[new_x][new_y] and (new_x,new_y) not in ocean:
                            q.append((new_x, new_y))
        
        for i in range(b):
            dfs(i,0,pacific)
            dfs(i,l-1,atlantic)
        
        for j in range(l):
            dfs(0,j,pacific)
            dfs(b-1,j, atlantic)
        
        return list(pacific & atlantic)