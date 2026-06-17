import streamlit as st
import matplotlib.pyplot as plt

from option_pricing.black_scholes import BlackScholes
from option_pricing.monte_carlo import MonteCarloOptionPricer
from option_pricing.greeks import Greeks
from option_pricing.visualizations import simulate_stock_paths


st.set_page_config(
    page_title="Monte Carlo Option Pricing Engine",
    page_icon="📈",
    layout="wide"
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f172a, #1e293b, #020617);
        color: white;
    }

    h1, h2, h3 {
        color: #38bdf8;
    }

    .metric-card {
        background: rgba(255, 255, 255, 0.08);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid rgba(255,255,255,0.15);
        box-shadow: 0 4px 20px rgba(0,0,0,0.3);
        animation: fadeIn 1s ease-in-out;
    }

    @keyframes fadeIn {
        from {opacity: 0; transform: translateY(10px);}
        to {opacity: 1; transform: translateY(0);}
    }

    .subtitle {
        color: #cbd5e1;
        font-size: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("Monte Carlo Option Pricing Engine")
st.markdown(
    "<p class='subtitle'>Price European options using Black-Scholes and Monte Carlo simulation.</p>",
    unsafe_allow_html=True
)

st.sidebar.header("Option Inputs")

S = st.sidebar.slider("Stock Price", 50.0, 200.0, 100.0)
K = st.sidebar.slider("Strike Price", 50.0, 200.0, 100.0)
T = st.sidebar.slider("Time to Maturity", 0.1, 5.0, 1.0)
r = st.sidebar.slider("Risk-Free Rate", 0.0, 0.15, 0.05)
sigma = st.sidebar.slider("Volatility", 0.05, 1.0, 0.20)
simulations = st.sidebar.slider("Monte Carlo Simulations", 1000, 200000, 50000, step=1000)

bs_model = BlackScholes(S, K, T, r, sigma)
mc_model = MonteCarloOptionPricer(S, K, T, r, sigma, simulations=simulations)
greek_model = Greeks(S, K, T, r, sigma)

bs_call = bs_model.call_price()
bs_put = bs_model.put_price()
mc_call = mc_model.call_price()
mc_put = mc_model.put_price()

st.subheader("Pricing Results")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"<div class='metric-card'><h3>Black-Scholes Call</h3><h2>${bs_call:.2f}</h2></div>", unsafe_allow_html=True)

with col2:
    st.markdown(f"<div class='metric-card'><h3>Monte Carlo Call</h3><h2>${mc_call:.2f}</h2></div>", unsafe_allow_html=True)

with col3:
    st.markdown(f"<div class='metric-card'><h3>Black-Scholes Put</h3><h2>${bs_put:.2f}</h2></div>", unsafe_allow_html=True)

with col4:
    st.markdown(f"<div class='metric-card'><h3>Monte Carlo Put</h3><h2>${mc_put:.2f}</h2></div>", unsafe_allow_html=True)

st.subheader("Greeks")

g1, g2, g3, g4 = st.columns(4)

g1.metric("Call Delta", f"{greek_model.call_delta():.4f}")
g2.metric("Put Delta", f"{greek_model.put_delta():.4f}")
g3.metric("Gamma", f"{greek_model.gamma():.4f}")
g4.metric("Vega", f"{greek_model.vega():.4f}")

st.subheader("Simulated Stock Price Paths")

paths = simulate_stock_paths(S, T, r, sigma, simulations=20)

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(paths)
ax.set_title("Monte Carlo Simulated Stock Paths")
ax.set_xlabel("Time Steps")
ax.set_ylabel("Stock Price")
ax.grid(True)

st.pyplot(fig)

st.subheader("Terminal Stock Price Distribution")

terminal_prices = mc_model.simulate_terminal_prices()

fig2, ax2 = plt.subplots(figsize=(10, 5))
ax2.hist(terminal_prices, bins=50, edgecolor="black")
ax2.set_title("Distribution of Terminal Stock Prices")
ax2.set_xlabel("Terminal Stock Price")
ax2.set_ylabel("Frequency")
ax2.grid(True)

st.pyplot(fig2)