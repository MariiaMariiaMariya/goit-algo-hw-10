import timeit

coins = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount):
    result = {}

    for coin in coins:
        count = amount // coin

        if count > 0:
            result[coin] = count
            amount -= coin * count

    return result


def find_min_coins(amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin

    result = {}
    current_amount = amount

    while current_amount > 0:
        coin = coin_used[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin

    return result


if __name__ == "__main__":
    amount = 113

    print("Greedy:", find_coins_greedy(amount))
    print("Dynamic:", find_min_coins(amount))

    greedy_time = timeit.timeit(lambda: find_coins_greedy(10000), number=1000)
    dp_time = timeit.timeit(lambda: find_min_coins(10000), number=1000)

    print(f"Greedy time: {greedy_time}")
    print(f"Dynamic programming time: {dp_time}")