class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        '''
        dfs: 4 dires [i,j]->grid, k->word
            base case:
                k == len(word) -> true
                ij check, word[k] == board[i][j]?, visited or not

            temp = board[i][j]
            visited: A -> "."

            4 dires: for
                
                recovery

        tc: O(m*n*3^L)
        sc: O(L)
        '''

        dires = [(0,1),(1,0),(0,-1),(-1,0)]
        m,n = len(board),len(board[0])

        word_c = Counter(word)
        chars = []
        for row in board:
            for c in row:
                chars.append(c)
        board_c = Counter(chars)

        for k,v in word_c.items():
            if board_c[k] < v:
                return False

        def dfs(i,j,k):
            #base case:
            if k == len(word):
                return True
            # ij check, word[k] == board[i][j]?, visited or not
            if i < 0 or i >= m or j < 0 or j >= n or word[k] != board[i][j]:
                return False
            
            temp = board[i][j]
            board[i][j] = "."

            for di, dj in dires:
                x = di+i
                y = dj+j
                if dfs(x,y,k+1):
                    return True
            
            board[i][j] = temp
            return False
        
        for i in range(m):
            for j in range(n):
                if dfs(i,j,0):
                    return True
        
        return False



        