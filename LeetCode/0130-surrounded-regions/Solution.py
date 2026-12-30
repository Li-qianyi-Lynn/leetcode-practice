class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        dfs: 找边 ——Z
        iterate matrix o -> X
        z -> o
        """

        m,n = len(board),len(board[0])
        dires = [(0,1),(1,0),(0,-1),(-1,0)]

        def dfs(i,j):
            if i <0 or i >=m or j < 0 or j >= n or board[i][j] == "X" or board[i][j] == "Z":
                return
            

            board[i][j] = "Z"
            for di,dj in dires:
                x,y = di+i,dj+j
                dfs(x,y)
        

        for i in range(m):
            dfs(i,0)
            dfs(i,n-1)

        for j in range(n):
            dfs(0,j)
            dfs(m-1,j)
        
        for i in range(m):
            for j in range(n):
                if board[i][j] == "O":
                    board[i][j] = "X"
                
                if board[i][j] == "Z":
                    board[i][j] = "O"

        

        


        