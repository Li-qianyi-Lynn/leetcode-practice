class Solution {
    int[][] dires = new int[][]{{0,1},{0, -1},{-1,0},{1,0}};
    public boolean exist(char[][] board, String word) {
        int m = board.length; //row
        int n = board[0].length; // col

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (board[i][j] == word.charAt(0)){ 
                    if (dfs(board, i, j, 0, word)) {
                        return true;

                    }
                }
            }
        }
        return false;
        
    }

    private boolean dfs(char[][] board, int row, int col, int idx, String word) {
        // base case : check out of range
        int m = board.length;
        int n = board[0].length; // col

      
        if (row < 0 || row >= m || col < 0 || col >= n || board[row][col] != word.charAt(idx)) {
            return false;
        }
        // if (board[row][col] == '#') {
        //     return false;
        // }
        if (idx == word.length() -1) {
            return true;
        }
        char temp = board[row][col];
        board[row][col] = '#';

        for (int[] dir : dires) {
            int x = row + dir[0]; 
            int y = col + dir[1];

            if (dfs(board, x, y, idx+1, word)) {
                board[row][col] = temp;
                return true;
            }
        }
        board[row][col] = temp;
        return false;


    }


}

/**

input: char[][] board, string word
output: boolean

adjacent cells int[][]dirs
not be used more than once: change visited to #

dfs + int[][]dirs
 */