from option_pricing.monte_carlo import MonteCarloOptionPricer


def test_monte_carlo_call_price_close_to_black_scholes():
    model = MonteCarloOptionPricer(100, 100, 1, 0.05, 0.20, simulations=100000, seed=42)

    call_price = model.call_price()

    assert 10.3 <= call_price <= 10.7


def test_monte_carlo_put_price_close_to_black_scholes():
    model = MonteCarloOptionPricer(100, 100, 1, 0.05, 0.20, simulations=100000, seed=42)

    put_price = model.put_price()

    assert 5.3 <= put_price <= 5.8