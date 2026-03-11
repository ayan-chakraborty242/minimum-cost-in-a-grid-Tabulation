class Solution:
    def minCost(self,grid):
        rows= len(grid)
        cols = len(grid[0])
        
        dp = [[0]*cols for _ in range(rows)]
        dp[0][0]=grid[0][0]
        
        #fill first row
        for i in range(1,cols):
            dp[0][i]= (dp[0][i-1]) + grid[0][i]
            
        #fill first column
        for j in range(1,rows):
            dp[j][0]=(dp[j-1][0])+grid[j][0]
             
        #fill all rows and columns data 
        for i in range(1,rows):
            for j in range(1,cols):
                dp[i][j]=min(dp[i-1][j],dp[i][j-1])+grid[i][j]
                
                
        return dp[rows-1][cols-1]
    
    
grid= [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
obj = Solution()
print(obj.minCost(grid))