import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np

def plot_all(paths_coin, paths_aapl, S0_coin, S0_aapl,
             mc_price_coin, mc_price_aapl,
             bsm_coin, bsm_aapl,
             sigma_coin, sigma_aapl,
             mu_coin, mu_aapl):

    # Increase figure size for the new 3-column top row
    fig = plt.figure(figsize=(22, 12))
    fig.patch.set_facecolor('#0a0e1a')

    # Create a 2x3 grid: Top row has 3 plots, Bottom row has 1 spanning plot
    gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.4, wspace=0.3)

    fig.suptitle(
        'European Call Option Dashboard — Monte Carlo vs Black-Scholes\nHistorical Analysis: COIN vs AAPL',
        fontsize=18, color='white', fontweight='bold', y=0.98
    )

    COIN_COLOR  = '#f97316'
    AAPL_COLOR  = '#06b6d4'
    GRID_COLOR  = '#1e2535'
    BG_COLOR    = '#0d1321'
    TEXT_COLOR  = '#a0aec0'

    def style_axis(ax, title):
        ax.set_facecolor(BG_COLOR)
        ax.set_title(title, color='white', fontsize=12, fontweight='bold', pad=15)
        ax.tick_params(colors=TEXT_COLOR, labelsize=9)
        ax.xaxis.label.set_color(TEXT_COLOR)
        ax.yaxis.label.set_color(TEXT_COLOR)
        ax.grid(True, color=GRID_COLOR, linewidth=0.5, linestyle='--', alpha=0.7)
        ax.set_axisbelow(True)
        for spine in ax.spines.values():
            spine.set_edgecolor('#1e2535')

    # ── Plot 1: COIN GBM Paths (Top Left) ───────────────────────────────────
    ax1 = fig.add_subplot(gs[0, 0])
    style_axis(ax1, '① COIN — Price Paths')

    for i in range(min(300, paths_coin.shape[0])):
        ax1.plot(paths_coin[i], color=COIN_COLOR, alpha=0.03, linewidth=0.4)

    mean_path_coin = paths_coin.mean(axis=0)
    ax1.plot(mean_path_coin, color=COIN_COLOR, linewidth=2, label='Mean Path', zorder=5)
    ax1.axhline(S0_coin, color='white', linewidth=1, linestyle='--', alpha=0.5)
    ax1.set_ylabel('Price ($)')

    stats_coin = (f"σ = {sigma_coin:.1%}\nBSM: ${bsm_coin['price']:.2f}")
    ax1.text(0.05, 0.95, stats_coin, transform=ax1.transAxes, color=COIN_COLOR, 
             fontsize=9, verticalalignment='top', bbox=dict(facecolor=BG_COLOR, alpha=0.6))

    # ── Plot 3: Terminal Price Distribution (Top Middle) ────────────────────
    # This is your new 3rd graph positioned in between the two path plots
    ax3 = fig.add_subplot(gs[0, 1])
    style_axis(ax3, '③ Terminal Price Distribution (S_T)')
    
    # Get final prices from paths (last column)
    final_coin = paths_coin[:, -1]
    final_aapl = paths_aapl[:, -1]
    
    ax3.hist(final_coin, bins=50, color=COIN_COLOR, alpha=0.5, density=True, label='COIN')
    ax3.hist(final_aapl, bins=50, color=AAPL_COLOR, alpha=0.5, density=True, label='AAPL')
    
    # Add vertical lines for Strike (assuming K=S0)
    ax3.axvline(S0_coin, color=COIN_COLOR, linestyle='--', linewidth=1.5, label=f'K_COIN: {S0_coin:.0f}')
    ax3.axvline(S0_aapl, color=AAPL_COLOR, linestyle='--', linewidth=1.5, label=f'K_AAPL: {S0_aapl:.0f}')
    
    ax3.set_xlabel('Price at Expiry ($)')
    ax3.set_ylabel('Probability Density')
    ax3.legend(fontsize=8, facecolor=BG_COLOR, labelcolor='white')

    # ── Plot 2: AAPL GBM Paths (Top Right) ──────────────────────────────────
    ax2 = fig.add_subplot(gs[0, 2])
    style_axis(ax2, '② AAPL — Price Paths')

    for i in range(min(300, paths_aapl.shape[0])):
        ax2.plot(paths_aapl[i], color=AAPL_COLOR, alpha=0.03, linewidth=0.4)

    mean_path_aapl = paths_aapl.mean(axis=0)
    ax2.plot(mean_path_aapl, color=AAPL_COLOR, linewidth=2, label='Mean Path', zorder=5)
    ax2.axhline(S0_aapl, color='white', linewidth=1, linestyle='--', alpha=0.5)

    stats_aapl = (f"σ = {sigma_aapl:.1%}\nBSM: ${bsm_aapl['price']:.2f}")
    ax2.text(0.05, 0.95, stats_aapl, transform=ax2.transAxes, color=AAPL_COLOR, 
             fontsize=9, verticalalignment='top', bbox=dict(facecolor=BG_COLOR, alpha=0.6))

    # ── Plot 4: MC vs BSM Comparison (Bottom Spanning) ──────────────────────
    # We make this span all 3 columns of the bottom row for better visibility
    ax4 = fig.add_subplot(gs[1, :])
    style_axis(ax4, '④ Model Comparison: Monte Carlo vs Black-Scholes Price')

    categories = ['COIN Monte Carlo', 'COIN Black-Scholes', 'AAPL Monte Carlo', 'AAPL Black-Scholes']
    values     = [mc_price_coin, bsm_coin['price'], mc_price_aapl, bsm_aapl['price']]
    colors     = [COIN_COLOR, '#fb923c', AAPL_COLOR, '#22d3ee']
    
    bars = ax4.bar(categories, values, color=colors, width=0.4, zorder=3)

    for bar, val in zip(bars, values):
        ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                 f'${val:.4f}', ha='center', va='bottom', color='white', fontweight='bold')

    # Divergence text
    coin_div = mc_price_coin - bsm_coin['price']
    aapl_div = mc_price_aapl - bsm_aapl['price']
    
    ax4.text(0.25, 0.85, f'Divergence: ${coin_div:+.4f}', transform=ax4.transAxes, 
             color=COIN_COLOR, fontweight='bold', ha='center', bbox=dict(facecolor=BG_COLOR, alpha=0.8))
    ax4.text(0.75, 0.85, f'Divergence: ${aapl_div:+.4f}', transform=ax4.transAxes, 
             color=AAPL_COLOR, fontweight='bold', ha='center', bbox=dict(facecolor=BG_COLOR, alpha=0.8))

    plt.savefig('results.png', dpi=150, bbox_inches='tight', facecolor='#0a0e1a')
    plt.show()
    print("\n✓ Dashboard saved as results.png")