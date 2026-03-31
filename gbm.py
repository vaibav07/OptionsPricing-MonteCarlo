import numpy as np

def simulate_gbm_path(S0, mu, sigma, T, n_steps, risk_neutral=True, r=0.05):
    dt = T / n_steps
    drift = r if risk_neutral else mu
    prices = [S0]
    for _ in range(n_steps):
        Z = np.random.normal()
        S_next = prices[-1] * np.exp((drift - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z)
        prices.append(S_next)
    return np.array(prices)