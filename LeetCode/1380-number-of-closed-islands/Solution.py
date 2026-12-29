class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        m,n = len(grid),len(grid[0])
        dires = [(0,1),(1,0),(0,-1),(-1,0)]

        def dfs(i,j):
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] == 1:
                return
            
            grid[i][j] = 1
            for di,dj in dires:
                x = i + di
                y = j + dj
                dfs(x,y)


        for i in range(m):
            for j in range(n):
                if (i ==0 or i == m-1 or j == 0 or j == n-1) and grid[i][j] == 0:
                    dfs(i,j) 
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    count += 1
                    dfs(i,j) 
        return count

        

        