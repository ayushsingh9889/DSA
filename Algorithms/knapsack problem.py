# def Knapsack_recursive(weight, value, capacity, n):
#     if n==0 or capacity==0:
#         return 0

#     if(weight[n-1]>capacity):
#         return Knapsack_recursive(weight, value, capacity, n-1)

#     include = value[n-1] + Knapsack_recursive(
#         weight, value, capacity - weight[n-1], n-1
#     )

#     exclude = Knapsack_recursive(weight,values, capacity, n-1)
#     return max(include, exclude)

def knapsack(wt, value, capacity):
    n = len(wt)

    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if wt[i - 1] <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    value[i - 1] + dp[i - 1][w - wt[i - 1]]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]


weight = [2, 3, 4, 5]
values = [3, 4, 5, 6]
print("max profit is", knapsack(weight, values, 5))

