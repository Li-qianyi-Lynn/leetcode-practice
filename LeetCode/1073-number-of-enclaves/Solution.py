class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        '''
        dfs: 把与boundary 接触的land cell 1-》 0
        iteration: count 1's
        '''

        m,n = len(grid),len(grid[0])
        dires = [(0,1),(1,0),(0,-1),(-1,0)]

        def dfs(i,j):
            #base case
            if i < 0 or i>= m or j < 0 or j >= n or grid[i][j] == 0:
                return
            
            grid[i][j] = 0

            # four dires
            for di,dj in dires:
                x,y = di + i, dj + j
                dfs(x,y)
        

        for i in range(m):
            dfs(i,0)
            dfs(i,n-1)
        for j in range(n):
            dfs(0,j)
            dfs(m-1,j)
        
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    count+=1
        
        return count


        