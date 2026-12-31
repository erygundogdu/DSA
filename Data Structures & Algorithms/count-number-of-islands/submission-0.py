class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        def dfs(idx_y,idx_x,grid,dirs):
            grid[idx_y][idx_x] = "0"
            for dx,dy in dirs:
                ny = dy+idx_y
                nx = dx+idx_x
                if 0 <= nx < len(grid[0]) and 0 <= ny < len(grid):
                    if grid[ny][nx] != "0":
                        dfs(ny,nx,grid,dirs)

        ones = []
        dirs = [(-1,0),(0,1),(1,0),(0,-1)]
        cnt = 0
        #grid = [[0] * len(grid[0]) for _ in range(len(grid))]
        grid = grid.copy()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "0":
                    continue
                dfs(i,j,grid,dirs)
                cnt +=1
        return cnt



        
        



            
    

        