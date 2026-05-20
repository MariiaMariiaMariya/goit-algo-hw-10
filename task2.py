import random
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad

def f(x):
    return x ** 2

def monte_carlo_integral(a, b, n):
    total = 0

    for _ in range(n):
        x = random.uniform(a, b)
        total += f(x)

    average_value = total / n
    integral = (b - a) * average_value

    return integral

if __name__ == "__main__":
    a = 0
    b = 2
    n = 100000

    monte_carlo_result = monte_carlo_integral(a, b, n)

    quad_result, error = quad(f, a, b)

    print(f"Monte Carlo result: {monte_carlo_result}")
    print(f"Quad result: {quad_result}")
    print(f"Error estimate from quad: {error}")
    print(f"Difference: {abs(monte_carlo_result - quad_result)}")

    x = np.linspace(a, b, 100)
    y = f(x)

    plt.plot(x, y, label="f(x) = x²")
    plt.fill_between(x, y, alpha=0.3)
    plt.title("Integral of f(x) = x² on [0, 2]")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid()
    plt.show()