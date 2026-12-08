class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])

        def dfs(r,c):
            if r<0 or c<0 or r>=n or c>=m or grid[r][c]==0:
                return

            grid[r][c]=0
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)

        for i in range(n):
            dfs(i,0)
            dfs(i,m-1)

        for j in range(m):
            dfs(0,j)
            dfs(n-1,j)
        count = 0
        for row in grid:
            for cell in row:
                if cell ==1:
                    count+=1

        return count