""" In this assignment, you will build a Tallest Bar Scanner using Python arrays. They will calculate stock profit by accumulating positive price differences, build
left and right tallest bar arrays, and use them to solve the rainwater trapped problem. """


print("Stocks Buy - Sell")

prices = [400, 287, 250, 510, 60, 540, 700]

print(f"Prices: {prices}")

profit = 0

for i in range(1, len(prices)):
    if prices[i] > prices[i - 1]:
        gain = prices[i] - prices[i - 1]

        profit = profit + gain

        print(f"Buy At: {prices[i - 1]}")
        print(f"Sell At: {prices[i]}")
        print(f"Gain: {gain}")

print(f"Max Profit: {profit}")
print()

print("Profit Accumulation")

totalProfit = 0

for j in range(1, len(prices)):
    dailyDiff = prices[j] - prices[j - 1]

    if dailyDiff > 0:
        totalProfit = totalProfit + dailyDiff
        print(f"Profit Added: {dailyDiff}")

print(f"Accumulated: {totalProfit}")
print()

print("Left & Right Tallest Bar")

heights = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
n = len(heights)

print(f"Heights: {heights}")

leftTallest = [0] * n
leftTallest[0] = heights[0]

for k in range(1, n):
    leftTallest[k] = max(leftTallest[k - 1], heights[k])


rightTallest = [0] * n
rightTallest[n - 1] = heights[n - 1]

for k in range(n - 2, -1, -1):
    rightTallest[k] = max(rightTallest[k + 1], heights[k])

print(f"Left Tallest: {leftTallest}")
print(f"Right Tallest: {rightTallest}")
print()

print("Trapped Rainwater")

water = 0

for k in range(n):
    trapped = min(leftTallest[k], rightTallest[k]) - heights[k]
    water = water + trapped

    print(f"Water at {k}: {trapped}")

print(f"Total Water Trapped: {water}")
