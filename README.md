![Python](https://img.shields.io/badge/Python-3.11-blue)
![NumPy](https://img.shields.io/badge/NumPy-Scientific-green)
![SciPy](https://img.shields.io/badge/SciPy-Finance-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Pytest](https://img.shields.io/badge/Pytest-Tested-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow)

# Monte Carlo Option Pricing Engine

A Python-based financial modeling project that prices European call and put options using both the Black-Scholes model and Monte Carlo simulation. The project also calculates key option Greeks and visualizes simulated stock price paths.

## Features

- European call and put option pricing
- Black-Scholes closed-form pricing
- Monte Carlo simulation using Geometric Brownian Motion
- Greeks calculation:
  - Delta
  - Gamma
  - Vega
- Stock path visualization
- Terminal price distribution visualization
- Unit testing with Pytest

## Tech Stack

- Python
- NumPy
- SciPy
- Matplotlib
- Pytest

## How to Run

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1

Run the interactive dashboard:

```powershell
streamlit run app.py