class Solution:
    def dfs(self,i,j,grid,vis,n,m):
        vis[i][j]=1
        delta_row=[0,0,-1,1]
        delta_col=[-1,1,0,0]
        for k in range(4):
            n_row=delta_row[k]+i
            n_col=delta_col[k]+j
            if(n_row>=0 and n_row<n and n_col>=0 and n_col<m and grid[n_row][n_col]=="1"):
                if(vis[n_row][n_col]!=1):
                    vis[n_row][n_col]=1
                    self.dfs(n_row,n_col,grid,vis,n,m)

    def numIslands(self, grid: List[List[str]]) -> int:
        n=len(grid)
        m=len(grid[0])
        vis=[[0]*m for i in range(n)]
        cnt=0
        for i in range(n):
            for j in range(m):
                if(vis[i][j]!=1 and grid[i][j]=="1"):
                    self.dfs(i,j,grid,vis,n,m)
                    cnt+=1
        return cnt
        