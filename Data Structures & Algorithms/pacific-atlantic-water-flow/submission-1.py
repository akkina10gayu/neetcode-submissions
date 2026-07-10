class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights:
            return []
        
        pacific, atlantic = set(), set()
        l, b = len(heights[0]), len(heights)

        def dfs(x,y,ocean):
            if (x,y) not in ocean:
                ocean.add((x,y))
                directions = [(1,0), (0,1), (-1,0), (0,-1)]
                for dx, dy in directions:
                    new_x, new_y = x+dx, y+dy
                    if -1<new_x<b and -1<new_y<l and (new_x, new_y) not in ocean and heights[new_x][new_y]>=heights[x][y]:
                        dfs(new_x, new_y, ocean)

        for i in range(b):
            dfs(i,0,pacific)
            dfs(i,l-1,atlantic)

        for j in range(l):
            dfs(0,j,pacific)
            dfs(b-1,j,atlantic)
        
        return list(pacific & atlantic)

        # if not heights:
        #     return []
        # atlantic, pacific = set(), set()
        # l = len(heights[0])
        # b = len(heights)

        # def dfs(r,c,ocean):
        #     if not (r,c) in ocean:
        #         ocean.add((r,c))
        #         if r-1>=0 and (r-1,c) not in ocean and heights[r-1][c] >= heights[r][c]:
        #             dfs(r-1,c,ocean)
        #         if c-1>=0 and (r,c-1) not in ocean and heights[r][c-1] >= heights[r][c]:
        #             dfs(r,c-1,ocean)
        #         if r+1<b and (r+1,c) not in ocean and heights[r+1][c] >= heights[r][c]:
        #             dfs(r+1,c,ocean)
        #         if c+1<l and (r,c+1) not in ocean and heights[r][c+1] >= heights[r][c]:
        #             dfs(r,c+1,ocean)
        
        # for i in range(b):
        #     dfs(i,0,pacific)
        #     dfs(i,l-1,atlantic)

        # for j in range(l):
        #     dfs(0,j,pacific)
        #     dfs(b-1,j,atlantic)

        # return list(pacific & atlantic)