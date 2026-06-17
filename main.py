from option_pricing.black_scholes import BlackScholes
from option_pricing.monte_carlo import MonteCarloOptionPricer


def main():
    S = 100
    K = 100
    T = 1
    r = 0.05
    sigma = 0.20

    bs_model = BlackScholes(S, K, T, r, sigma)
    mc_model = MonteCarloOptionPricer(S, K, T, r, sigma, simulations=100000)

    print("European Option Pricing")
    print("-----------------------")
    print("Black-Scholes Call Price:", round(bs_model.call_price(), 2))
    print("Monte Carlo Call Price:", round(mc_model.call_price(), 2))
    print()
    print("Black-Scholes Put Price:", round(bs_model.put_price(), 2))
    print("Monte Carlo Put Price:", round(mc_model.put_price(), 2))


if __name__ == "__main__":
    main()