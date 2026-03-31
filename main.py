from data_loader import load_stock_data
from monte_carlo import monte_carlo_call
from black_scholes import bsm_call

r = 0.053
T = 1.0

S0_aapl, mu_aapl, sigma_aapl, closes_aapl, lr_aapl = load_stock_data(
    "AAPL", start="2020-01-01", end="2026-03-24"
)
S0_coin, mu_coin, sigma_coin, closes_coin, lr_coin = load_stock_data(
    "COIN", start="2020-01-01", end="2026-03-24"
)

mc_price_aapl, std_err_aapl, paths_aapl = monte_carlo_call(
    S0=S0_aapl, K=S0_aapl, T=T, r=r, sigma=sigma_aapl,
    n_sims=10000, n_steps=252
)
mc_price_coin, std_err_coin, paths_coin = monte_carlo_call(
    S0=S0_coin, K=S0_coin, T=T, r=r, sigma=sigma_coin,
    n_sims=10000, n_steps=252
)

bsm_aapl = bsm_call(S=S0_aapl, K=S0_aapl, T=T, r=r, sigma=sigma_aapl)
bsm_coin = bsm_call(S=S0_coin, K=S0_coin, T=T, r=r, sigma=sigma_coin)

for name, mc_price, std_err, bsm in [
    ("AAPL", mc_price_aapl, std_err_aapl, bsm_aapl),
    ("COIN", mc_price_coin, std_err_coin, bsm_coin),
]:
    print(f"\n{'─'*40}")
    print(f"  {name}")
    print(f"{'─'*40}")
    print(f"  BSM Price   : ${bsm['price']:.4f}")
    print(f"  MC Price    : ${mc_price:.4f}")
    print(f"  Std Error   : ${std_err:.4f}")
    print(f"  95% CI      : [${mc_price - 1.96*std_err:.4f}, ${mc_price + 1.96*std_err:.4f}]")
    print(f"  Divergence  : ${mc_price - bsm['price']:.4f}")
    print(f"  Delta       : {bsm['delta']:.4f}")
    print(f"  Gamma       : {bsm['gamma']:.5f}")
    print(f"  Vega        : {bsm['vega']:.4f}")
    print(f"  Theta/day   : {bsm['theta']:.4f}")
    print(f"\n  ── Hedging Performance ──")
    print(f"  Delta (hedge ratio) : {bsm['delta']:.4f} shares per option")
    print(f"  Gamma (hedge drift) : {bsm['gamma']:.5f}")
    print(f"  To hedge 1 call: hold {bsm['delta']:.4f} shares of stock")
    print(f"  If stock moves $1: option moves ${bsm['delta']:.4f}")

from visualizer import plot_all


plot_all(paths_aapl, paths_coin, S0_aapl, S0_coin,
         mc_price_aapl, mc_price_coin,
         bsm_aapl, bsm_coin,
         sigma_aapl, sigma_coin,
         mu_aapl, mu_coin)