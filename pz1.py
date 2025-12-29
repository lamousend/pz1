# Вершина лестницы

def climb_stairs(n):
    if n <= 1:
        return 1
    a, b = 1, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

# Максимальная сумма подотрезка

def max_subarray(nums):
    max_sum = current = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)
        max_sum = max(max_sum, current)
    return max_sum

# Размен монет

def min_coins(n):
    coins = [1, 3, 4]
    dp = [float('inf')] * (n + 1)
    dp[0] = 0

    for i in range(1, n + 1):
        for c in coins:
            if i >= c:
                dp[i] = min(dp[i], dp[i - c] + 1)
    return dp[n]

# Редакционное расстояние

def levenshtein(s, t):
    n = len(s)
    dp = [[0] * (n + 1) for _ in range(n + 1)]

    for i in range(n + 1):
        dp[i][0] = i
        dp[0][i] = i

    for i in range(1, n + 1):
        for j in range(1, n + 1):
            cost = 0 if s[i - 1] == t[j - 1] else 1
            dp[i][j] = min(
                dp[i - 1][j] + 1,
                dp[i][j - 1] + 1,
                dp[i - 1][j - 1] + cost
            )
    return dp[n][n]


print("1. Количество способов подняться по лестнице:")
print(climb_stairs(5))

print("2. Максимальная сумма подотрезка:")
print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))

print("3. Минимальное количество монет для суммы:")
print(min_coins(6))

print("1. Редакционное расстояние:")
print(levenshtein("kitten", "sitten"))