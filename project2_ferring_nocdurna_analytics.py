"""
Ferring Canada - Project 2: Nocdurna (Desmopressin) New Starts & Nocturia Reduction Rate SPC
Seed: 153
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

rng = np.random.default_rng(153)
n_pts = 24
months = np.arange(1, n_pts + 1)

BLUE   = "#1F4E79"
ORANGE = "#E36C09"
TEAL   = "#00B0A8"
RED    = "#C00000"
LGREY  = "#F2F2F2"

# --- XmR: Nocdurna new starts/month ---
xbar = 184.2
scale = 22
data_xmr = rng.normal(xbar, scale * 0.45, n_pts)
data_xmr = np.clip(data_xmr, xbar - scale * 0.8, xbar + scale * 0.8)
data_xmr[3]  = 264.2   # ODB nocturia listing + CUA/CCS guideline
data_xmr[12] = 124.2   # COVID urology/GP suspension
data_xmr[20] = 264.8   # gender-specific dosing + elderly optimization

mr = np.abs(np.diff(data_xmr))
sigma = mr.mean() / 1.128
ucl_xmr = xbar + 3 * sigma
lcl_xmr = xbar - 3 * sigma

# --- p-Chart: 12-week nocturia episode reduction rate (>=33%) ---
pbar = 0.684
n_p = 400
data_p = rng.normal(pbar, 0.018, n_pts)
data_p = np.clip(data_p, pbar - 0.04, pbar + 0.04)
data_p[4]  = 0.574   # COVID deferred urology follow-up
data_p[13] = 0.784   # Ferring nocturia patient education + GP programme
data_p[21] = 0.594   # behavioural/lifestyle competition + patient mix

sigma_p = np.sqrt(pbar * (1 - pbar) / n_p)
ucl_p = pbar + 3 * sigma_p
lcl_p = pbar - 3 * sigma_p

fig, axes = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
for ax in axes: ax.set_facecolor(LGREY)

def ooc(v, u, l): return (v > u) | (v < l)

ax = axes[0]
ax.plot(months, data_xmr, color=BLUE, marker='o', ms=5, lw=1.6, zorder=3)
ax.axhline(xbar,    color=TEAL,   lw=1.4, ls='--', label=f'X-bar={xbar:.1f}')
ax.axhline(ucl_xmr, color=ORANGE, lw=1.2, ls='--', label=f'UCL={ucl_xmr:.1f}')
ax.axhline(lcl_xmr, color=ORANGE, lw=1.2, ls='--', label=f'LCL={lcl_xmr:.1f}')
ax.scatter(months[ooc(data_xmr, ucl_xmr, lcl_xmr)], data_xmr[ooc(data_xmr, ucl_xmr, lcl_xmr)], color=RED, s=60, zorder=5)
ax.set_title("Nocdurna New Starts/Month (XmR)", fontsize=11, color=BLUE, fontweight='bold')
ax.set_xlabel("Month", fontsize=9); ax.set_ylabel("New Starts", fontsize=9)
ax.legend(fontsize=7.5); ax.grid(True, alpha=0.3)

ax = axes[1]
ax.plot(months, data_p, color=BLUE, marker='o', ms=5, lw=1.6, zorder=3)
ax.axhline(pbar,  color=TEAL,   lw=1.4, ls='--', label=f'p-bar={pbar:.3f}')
ax.axhline(ucl_p, color=ORANGE, lw=1.2, ls='--', label=f'UCL={ucl_p:.3f}')
ax.axhline(lcl_p, color=ORANGE, lw=1.2, ls='--', label=f'LCL={lcl_p:.3f}')
ax.scatter(months[ooc(data_p, ucl_p, lcl_p)], data_p[ooc(data_p, ucl_p, lcl_p)], color=RED, s=60, zorder=5)
ax.set_title("12-Week Nocturia Reduction Rate (p-chart)", fontsize=11, color=BLUE, fontweight='bold')
ax.set_xlabel("Month", fontsize=9); ax.set_ylabel("Reduction Rate", fontsize=9)
ax.legend(fontsize=7.5); ax.grid(True, alpha=0.3)

plt.tight_layout()
out = os.path.join(os.path.dirname(__file__), "chart_p2.png")
plt.savefig(out, dpi=150, bbox_inches='tight')
plt.close()
print(f"Saved: {out}")
