import numpy as np


class MonteCarloOptionPricer:
    def __init__(
        self,
        stock_price,
        strike_price,
        time_to_maturity,
        risk_free_rate,
        volatility,
        simulations=10000,
        seed=42
    ):
        self.S = stock_price
        self.K = strike_price
        self.T = time_to_maturity
        self.r = risk_free_rate
        self.sigma = volatility
        self.simulations = simulations
        self.seed = seed

    def simulate_terminal_prices(self):
        np.random.seed(self.seed)

        Z = np.random.standard_normal(self.simulations)

        terminal_prices = self.S * np.exp(
            (self.r - 0.5 * self.sigma ** 2) * self.T
            + self.sigma * np.sqrt(self.T) * Z
        )

        return terminal_prices

    def call_price(self):
        terminal_prices = self.simulate_terminal_prices()
        payoffs = np.maximum(terminal_prices - self.K, 0)
        return np.exp(-self.r * self.T) * np.mean(payoffs)

    def put_price(self):
        terminal_prices = self.simulate_terminal_prices()
        payoffs = np.maximum(self.K - terminal_prices, 0)
        return np.exp(-self.r * self.T) * np.mean(payoffs)