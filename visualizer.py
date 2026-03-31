import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np

def plot_all(paths_coin, paths_aapl, S0_coin, S0_aapl,
             mc_price_coin, mc_price_aapl,
             bsm_coin, bsm_aapl,
             sigma_coin, sigma_aapl,
             mu_coin, mu_aapl):

    # Set up the figure with a deep navy background
    fig = plt.figure(figsize=(20, 14))
    fig.patch.set_facecolor('#0a0e1a')

    # Reverting to 2x2 Grid Spec
    gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.35, wspace=0.3)

    fig.suptitle(
        'European Call Option Analysis — Monte Carlo vs Black-Scholes\nAsset Comparison: COIN vs AAPL',
        fontsize=16, color='white', fontweight='bold', y=0.96
    )

    # Color Palette
    COIN_COLOR  = '#f97316' # Orange
    AAPL_COLOR  = '#06b6d4' # Cyan
    GRID_COLOR  = '#1e2535'
    BG_COLOR    = '#0d1321'
    TEXT_COLOR  = '#a0aec0'

    def style_axis(ax, title):
        ax.set_facecolor(BG_COLOR)
        ax.set_title(title, color='white', fontsize=11, fontweight='bold', pad=12)
        ax.tick_params(colors=TEXT_COLOR, labelsize=9)
        ax.xaxis.label.set_color(TEXT_COLOR)
        ax.yaxis.label.set_color(TEXT_COLOR)
        ax.grid(True, color=GRID_COLOR, linewidth=0.5, linestyle='--', alpha=0.7)
        ax.set_axisbelow(True)
        for spine in ax.spines.values():
            spine.set_edgecolor('#1e2535')

    # ── Plot 1: COIN GBM Paths (Top Left) ───────────────────────────────────
    ax1 = fig.add_subplot(gs[0, 0])
    style_axis(ax1, '① COIN — Simulated GBM Price Paths')

    # Plot 300 random paths for visual density
    for i in range(min(300, paths_coin.shape[0])):
        ax1.plot(paths_coin[i], color=COIN_COLOR, alpha=0.03, linewidth=0.4)

    mean_path_coin = paths_coin.mean(axis=0)
    ax1.plot(mean_path_coin, color=COIN_COLOR, linewidth=2.5, label='Mean Path', zorder=5)
    ax1.axhline(S0_coin, color='white', linewidth=1, linestyle='--', alpha=0.5, label=f'S₀ = ${S0_coin:.2f}')

    ax1.set_xlabel('Trading Days')
    ax1.set_ylabel('Simulated Price ($)')
    ax1.legend(fontsize=9, facecolor='#1a1f35', labelcolor='white', framealpha=0.8)

    stats_coin = (f"σ = {sigma_coin:.1%} | μ = {mu_coin:.1%}\n"
                  f"BSM = ${bsm_coin['price']:.3f} | MC = ${mc_price_coin:.3f}")
    ax1.text(0.02, 0.97, stats_coin, transform=ax1.transAxes, fontsize=8,
             color=COIN_COLOR, verticalalignment='top', fontweight='bold',
             bbox=dict(boxstyle='round,pad=0.5', facecolor=BG_COLOR, edgecolor=COIN_COLOR, alpha=0.9))

    # ── Plot 2: AAPL GBM Paths (Top Right) ──────────────────────────────────
    ax2 = fig.add_subplot(gs[0, 1])
    style_axis(ax2, '② AAPL — Simulated GBM Price Paths')

    for i in range(min(300, paths_aapl.shape[0])):
        ax2.plot(paths_aapl[i], color=AAPL_COLOR, alpha=0.03, linewidth=0.4)

    mean_path_aapl = paths_aapl.mean(axis=0)
    ax2.plot(mean_path_aapl, color=AAPL_COLOR, linewidth=2.5, label='Mean Path', zorder=5)
    ax2.axhline(S0_aapl, color='white', linewidth=1, linestyle='--', alpha=0.5, label=f'S₀ = ${S0_aapl:.2f}')

    ax2.set_xlabel('Trading Days')
    ax2.set_ylabel('Simulated Price ($)')
    ax2.legend(fontsize=9, facecolor='#1a1f35', labelcolor='white', framealpha=0.8)

    stats_aapl = (f"σ = {sigma_aapl:.1%} | μ = {mu_aapl:.1%}\n"
                  f"BSM = ${bsm_aapl['price']:.3f} | MC = ${mc_price_aapl:.3f}")
    ax2.text(0.02, 0.97, stats_aapl, transform=ax2.transAxes, fontsize=8,
             color=AAPL_COLOR, verticalalignment='top', fontweight='bold',
             bbox=dict(boxstyle='round,pad=0.5', facecolor=BG_COLOR, edgecolor=AAPL_COLOR, alpha=0.9))

    # ── Plot 3: MC vs BSM Comparison (Bottom Row - Spanning Across) ─────────
    # Changed to span the entire bottom row for better visual impact
    ax4 = fig.add_subplot(gs[1, :])
    style_axis(ax4, '③ MC vs BSM Option Price Comparison')

    categories = ['COIN\nMonte Carlo', 'COIN\nBlack-Scholes', 
                  'AAPL\nMonte Carlo', 'AAPL\nBlack-Scholes']
    values     = [mc_price_coin, bsm_coin['price'], mc_price_aapl, bsm_aapl['price']]
    colors     = [COIN_COLOR, '#c2410c', AAPL_COLOR, '#0e7490'] # Darker shades for BSM bars
    
    bars = ax4.bar(categories, values, color=colors, width=0.4, zorder=3, 
                   edgecolor='white', linewidth=0.5)

    # Adding price labels on top of bars
    for bar, val in zip(bars, values):
        ax4.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5,
                 f'${val:.4f}', ha='center', va='bottom', 
                 color='white', fontsize=10, fontweight='bold')

    # Divergence Annotations
    coin_div = mc_price_coin - bsm_coin['price']
    aapl_div = mc_price_aapl - bsm_aapl['price']
    
    ax4.text(0.25, 0.88, f'Divergence: ${coin_div:+.4f}', transform=ax4.transAxes, 
             fontsize=9, color=COIN_COLOR, ha='center', fontweight='bold',
             bbox=dict(boxstyle='round,pad=0.4', facecolor=BG_COLOR, edgecolor=COIN_COLOR))
             
    ax4.text(0.75, 0.88, f'Divergence: ${aapl_div:+.4f}', transform=ax4.transAxes, 
             fontsize=9, color=AAPL_COLOR, ha='center', fontweight='bold',
             bbox=dict(boxstyle='round,pad=0.4', facecolor=BG_COLOR, edgecolor=AAPL_COLOR))

    ax4.set_ylabel('European Call Option Price ($)')

    plt.savefig('results.png', dpi=150, bbox_inches='tight', facecolor='#0a0e1a')
    plt.show()
    print("\n✓ Plot updated: Terminal Price Graph removed. Saved as results.png")