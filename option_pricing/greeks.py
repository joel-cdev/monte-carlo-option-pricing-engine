import numpy as np
from scipy.stats import norm


class Greeks:
    def __init__(
        self,
        stock_price,
        strike_price,
        time_to_maturity,
        risk_free_rate,
        volatility
    ):
        self.S = stock_price
        self.K = strike_price
        self.T = time_to_maturity
        self.r = risk_free_rate
        self.sigma = volatility

    def d1(self):
        return (
            np.log(self.S / self.K)
            + (self.r + 0.5 * self.sigma**2) * self.T
        ) / (self.sigma * np.sqrt(self.T))

    def call_delta(self):
        return norm.cdf(self.d1())

    def put_delta(self):
        return norm.cdf(self.d1()) - 1

    def gamma(self):
        return norm.pdf(self.d1()) / (self.S * self.sigma * np.sqrt(self.T))

    def vega(self):
        return self.S * norm.pdf(self.d1()) * np.sqrt(self.T) / 100