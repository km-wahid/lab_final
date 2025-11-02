def knapsack(values, amount):
    n = len(values)
    
    dp = []
    for i in range(n+1):
        row = []
        for j in range(amount+1):
            row.append(0)
        dp.append(row)
    
    for i in range(n + 1):
        dp[i][0] = 1
        
    for i in range(1,n+1):
        for j in range(amount+1):
            if values[i-1] <= j:
                dp[i][j] =dp[i-1][j] + dp[i][j-values[i-1]]
                
            else:
                 dp[i][j] = dp[i-1][j]
                 
    return dp[n][amount]


values = [1,2,3]
amount = 4

print("Maximum ways:", knapsack(values, amount))