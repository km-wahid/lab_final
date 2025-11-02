def knapsack(values, profit, W):
    n = len(values)
    
    dp = []
    for i in range(n+1):
        row = []
        for j in range(W+1):
            row.append(0)
        dp.append(row)
        
        
    for i in range(1,n+1):
        for j in range( W+1):
            if profit[i-1] <= j:
                dp[i][j] =max(values[i-1] + dp[i-1][j-profit[i-1]],  dp[i-1][j])
                
            else:
                 dp[i][j] = dp[i-1][j]
                 
    return dp[n][W]


values = [1, 4, 5, 7]
profit = [1, 3, 4, 5]
W = 7

print("Maximum value:", knapsack(values, profit, W))