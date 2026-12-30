class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        '''
        i,j => k(idx)
        dfs + recursion
        dfs: start from board[i][j], match word[k:] -> bool
            -> base case
            -> temp
            -> try 4 dires 
            -> recover
        
        '''

        m,n = len(board),len(board[0])
        dires = [(0,1),(1,0),(0,-1),(-1,0)]

        def dfs(i,j,k):
            #base case
            if k == len(word):
                return True
            
            if i < 0 or i >= m or j < 0 or j >= n or board[i][j] == "." or board[i][j] != word[k]:
                return False
            
            temp = board[i][j] #!!!
            board[i][j] = "."
            for di,dj in dires:
                x = di + i
                y = dj + j

                if dfs(x,y,k+1):
                    return True
            
            board[i][j] = temp
            return False
        

        for i in range(m):
            for j in range(n):
                if dfs(i,j,0):
                    return True
        
        return False

        