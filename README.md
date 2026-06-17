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
- Streamlit
- Pytest

## How to Run

### Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
pip install -r requirements.txt
```

### Run the main script

```powershell
python main.py
```

### Run the interactive dashboard

```powershell
streamlit run app.py
```

### Run tests

```powershell
python -m pytest
```

## Example Output

```text
European Option Pricing
-----------------------
Black-Scholes Call Price: 10.45
Monte Carlo Call Price: 10.47

Black-Scholes Put Price: 5.57
Monte Carlo Put Price: 5.57

Greeks
------
Call Delta: 0.6368
Put Delta: -0.3632
Gamma: 0.0188
Vega: 0.3752
```

## Project Purpose

This project demonstrates:

- Probability and statistics
- Stochastic simulation
- Numerical methods
- Financial mathematics
- Object-oriented programming
- Data visualization
- Unit testing

This project was built to showcase practical applications of quantitative finance and Monte Carlo methods using Python.