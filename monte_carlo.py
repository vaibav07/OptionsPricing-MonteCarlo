import numpy as np

def monte_carlo_call(S0, K, T, r, sigma, n_sims=10000, n_steps=252):
    dt = T / n_steps
    Z = np.random.normal(size=(n_sims, n_steps))
    increments = np.exp((r - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z)
    price_paths = S0 * np.cumprod(increments, axis=1)
    S_T = price_paths[:, -1]
    payoffs = np.maximum(S_T - K, 0)
    mc_price = np.exp(-r * T) * np.mean(payoffs)
    std_err = np.exp(-r * T) * np.std(payoffs) / np.sqrt(n_sims)
    return mc_price, std_err, price_paths