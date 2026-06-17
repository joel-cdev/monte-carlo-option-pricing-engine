import numpy as np
import matplotlib.pyplot as plt


def simulate_stock_paths(
    stock_price,
    time_to_maturity,
    risk_free_rate,
    volatility,
    simulations=10,
    steps=252,
    seed=42
):
    np.random.seed(seed)

    dt = time_to_maturity / steps
    paths = np.zeros((steps + 1, simulations))
    paths[0] = stock_price

    for t in range(1, steps + 1):
        z = np.random.standard_normal(simulations)
        paths[t] = paths[t - 1] * np.exp(
            (risk_free_rate - 0.5 * volatility**2) * dt
            + volatility * np.sqrt(dt) * z
        )

    return paths


def plot_stock_paths(paths):
    plt.figure(figsize=(10, 6))
    plt.plot(paths)
    plt.title("Simulated Stock Price Paths")
    plt.xlabel("Time Steps")
    plt.ylabel("Stock Price")
    plt.grid(True)
    plt.show()


def plot_terminal_distribution(terminal_prices):
    plt.figure(figsize=(10, 6))
    plt.hist(terminal_prices, bins=50, edgecolor="black")
    plt.title("Distribution of Simulated Terminal Stock Prices")
    plt.xlabel("Terminal Stock Price")
    plt.ylabel("Frequency")
    plt.grid(True)
    plt.show()