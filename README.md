The aim of the project is to understand the application of stochastic calculus in financial
engineering through simulation. We will be analysing live stocks and run two simulations;
Geometric Brownian Motion based Monte Carlo Simulation & Black Scholes Merton Model
and analyse the difference in the following parameters:
1. Simulated GBM Price Paths
2. Monte Carlo vs Black Scholes Merton Option Price Comparison


Step 1: Real-World Data Acquisition
I have used the Yahoo Finance (yfinance) library to fetch historical market data for AAPL
(Apple) and COIN (Coinbase).
AAPL historically is a Low Volatility and Steady Positive Drift stock. It is a “Mega Cap”
company, having a predictable cash flow and a staple in institutional portfolios and ETFs like
the S&P 500

Step 2: Geometric Brownian Motion (GBM) Simulation
To predict future prices, the methodology uses a GBM model. This assumes that stock prices
follow a random walk with a consistent "drift" (average return) and "shock" (random
volatility).
Path Generation: The code generates thousands of potential price "paths" over a
one-year horizon (T = 1 year).

Step 3: Monte Carlo Valuation
Once the 10,000 price paths are simulated, the code calculates the Option Payoff

Step 4: Black-Scholes Analytical Comparison: 
The code simultaneously runs the Black-Scholes-Merton (BSM) formula.
Unlike the random nature of Monte Carlo, BSM uses a closed-form equation
involving the Cumulative Normal Distribution (N(d1) and N(d2)). 

Step 5: Statistical Error Analysis
Since Monte Carlo is an approximation, we include a validation layer:
Standard Error: Calculates the margin of error for the simulation by measuring the
noise (or random error) in our simulation. When we created the Monte-Carlo
simulation function, we have picked 10,000 paths in random to calculate average
payoff. 
Confidence Interval: We calculate the 95% confidence interval for the theoretical
value of our option. If the BSM price falls within this confidence interval, the
simulation is statistically valid.

Divergence Analysis: This is a direct comparison between the Monte-Carlo
simulation and BSM result, which is simply the difference between the option pricing
derived from the 2 methods. Ideally, we are expecting a divergence smaller than our
Standard Error, as the converse is an indicator that we need more simulations or there
might be an error in the path generation for GBM.

Step 6: Multi-Asset Visualization
The final step is the generation of a 4-panel dashboard using matplotlib:
Path Plots: Visualizing the potential prices for COIN vs. AAPL.
Bar Comparison: A direct side-by-side look at the BSM vs. MC prices for both
assets to highlight the accuracy of the models. 


