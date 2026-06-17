from option_pricing.black_scholes import BlackScholes
from option_pricing.monte_carlo import MonteCarloOptionPricer
from option_pricing.greeks import Greeks
from option_pricing.visualizations import (
    simulate_stock_paths,
    plot_stock_paths,
    plot_terminal_distribution
)


def main():
    S = 100
    K = 100
    T = 1
    r = 0.05
    sigma = 0.20

    bs_model = BlackScholes(S, K, T, r, sigma)
    mc_model = MonteCarloOptionPricer(S, K, T, r, sigma, simulations=100000)
    greek_model = Greeks(S, K, T, r, sigma)

    print("European Option Pricing")
    print("-----------------------")
    print("Black-Scholes Call Price:", round(bs_model.call_price(), 2))
    print("Monte Carlo Call Price:", round(mc_model.call_price(), 2))
    print()
    print("Black-Scholes Put Price:", round(bs_model.put_price(), 2))
    print("Monte Carlo Put Price:", round(mc_model.put_price(), 2))
    print()
    print("Greeks")
    print("------")
    print("Call Delta:", round(greek_model.call_delta(), 4))
    print("Put Delta:", round(greek_model.put_delta(), 4))
    print("Gamma:", round(greek_model.gamma(), 4))
    print("Vega:", round(greek_model.vega(), 4))

    paths = simulate_stock_paths(S, T, r, sigma, simulations=10)
    plot_stock_paths(paths)

    terminal_prices = mc_model.simulate_terminal_prices()
    plot_terminal_distribution(terminal_prices)


if __name__ == "__main__":
    main()