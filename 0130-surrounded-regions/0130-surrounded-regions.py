q=deque()
class Solution:
    def dfs(self,r,c,vis,board,n,m):
        vis[r][c]=1
        dr=[-1,1,0,0]
        dc=[0,0,1,-1]
        for i in range(4):
            n_row=dr[i]+r
            n_col=dc[i]+c
            if(n_row>=0 and n_row<n and n_col>=0 and n_col<m and board[n_row][n_col]=="O" and  vis[n_row][n_col]!=1):
                self.dfs(n_row,n_col,vis,board,n,m)
        
        

    def solve(self, board: list[list[str]]) -> None:
        n=len(board)
        m=len(board[0])

        vis=[[0]*m for i in range(n)]

        for i in range(n):
            for j in range(m):
                if(i==0 or j==0 or i==n-1 or j==m-1):
                    if(board[i][j]=="O"):
                        self.dfs(i,j,vis,board,n,m)
        
        for i in range(n):
            for j in range(m):
                if(board[i][j]=="O" and vis[i][j]!=1):
                    board[i][j]="X"

        