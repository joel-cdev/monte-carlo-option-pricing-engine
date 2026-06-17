import numpy as np
from scipy.stats import norm


class BlackScholes:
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

    def d2(self):
        return self.d1() - self.sigma * np.sqrt(self.T)

    def call_price(self):
        d1 = self.d1()
        d2 = self.d2()

        return (
            self.S * norm.cdf(d1)
            - self.K * np.exp(-self.r * self.T) * norm.cdf(d2)
        )

    def put_price(self):
        d1 = self.d1()
        d2 = self.d2()

        return (
            self.K * np.exp(-self.r * self.T) * norm.cdf(-d2)
            - self.S * norm.cdf(-d1)
        )