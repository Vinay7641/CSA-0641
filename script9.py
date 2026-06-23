def knapsack(wt, val, n, W):
    if n == 0 or W == 0:
        return 0

    if wt[n-1] > W:
        return knapsack(wt, val, n-1, W)

    return max(
        val[n-1] + knapsack(wt, val, n-1, W-wt[n-1]),
        knapsack(wt, val, n-1, W)
    )

wt = [10, 20, 30]
val = [60, 100, 120]
W = 50

print(knapsack(wt, val, len(wt), W))