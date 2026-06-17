from option_pricing.black_scholes import BlackScholes


def main():
    model = BlackScholes(
        stock_price=100,
        strike_price=100,
        time_to_maturity=1,
        risk_free_rate=0.05,
        volatility=0.20
    )

    print("European Call Price:", round(model.call_price(), 2))
    print("European Put Price:", round(model.put_price(), 2))


if __name__ == "__main__":
    main()