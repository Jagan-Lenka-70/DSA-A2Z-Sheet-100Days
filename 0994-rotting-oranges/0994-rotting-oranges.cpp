class Solution {
public:
    int orangesRotting(vector<vector<int>>& grid) {
        int rows = grid.size();
        int cols = grid[0].size();
        queue<pair<int,int>> q;
        int fresh = 0;
        for(int i = 0;i < rows ;i++){
            for(int j = 0;j < cols;j++){
                if(grid[i][j] == 2){
                    q.push({i,j});

                }else if(grid[i][j] == 1){
                    fresh++;
                }
            }
        }

        int min = 0;
        int dir[4][2] = {{1,0},{-1,0},{0,1},{0,-1}};
        while(!q.empty() && fresh > 0){
            int size = q.size();
            for(int k = 0;k < size;k++){
                auto[i,j] = q.front();
                q.pop();

                for(auto& d : dir){
                    int ni = i+d[0];
                    int nj = j + d[1];

                    if(ni < 0 || nj < 0 || ni >= rows || nj >= cols || grid[ni][nj] != 1 ){
                        continue;
                    }
                    grid[ni][nj] = 2;
                    fresh--;
                    q.push({ni,nj});
                }
            }
            min++;
        }
        return fresh == 0 ? min : -1;
    }
};