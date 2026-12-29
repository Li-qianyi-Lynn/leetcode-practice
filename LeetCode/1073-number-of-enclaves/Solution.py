class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        '''
        1. dfs: marked 1 as 0, dfs four directions
        2. count 1
        '''
        m = len(grid)
        n = len(grid[0])
        dires = [(0,1),(1,0),(0,-1),(-1,0)]
        def bfs(i,j):
            dq = deque([(i,j)])
            grid[i][j] = 0
            while dq:
                ci,cj = dq.popleft()
                for di, dj in dires:
                    x,y = ci+di, cj+dj
                    if 0 <= x < m and 0 <=y <n and grid[x][y] == 1:
                        grid[x][y] = 0
                        dq.append((x,y))

        def dfs(i,j):
            #base case
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] == 0:
                return
            
            grid[i][j] = 0
            for dire in dires:
                x = dire[0] + i
                y = dire[1] + j
                if 0 <= x < m  and 0 <=y <n and grid[x][y] == 1:
                    dfs(x,y)
        
        for i in range(m):
            for j in range(n):
                if (i == 0 or i == m-1 or j == 0 or j == n-1) and grid[i][j] == 1:
                    bfs(i,j)
        
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    count += 1
        
        return count

        