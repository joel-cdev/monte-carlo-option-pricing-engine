from option_pricing.black_scholes import BlackScholes


def test_black_scholes_call_price():
    model = BlackScholes(100, 100, 1, 0.05, 0.20)
    assert round(model.call_price(), 2) == 10.45


def test_black_scholes_put_price():
    model = BlackScholes(100, 100, 1, 0.05, 0.20)
    assert round(model.put_price(), 2) == 5.57