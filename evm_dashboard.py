"""
EVM Dashboard — Infrastructure Project Controls
Omar Ahmed Hassan
Calculates Earned Value Management metrics and generates
a performance dashboard for infrastructure projects.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import FancyBboxPatch
import warnings
warnings.filterwarnings('ignore')

# ── 1. LOAD DATA ──────────────────────────────────────────────────────────────

df = pd.read_csv('data/project_data.csv')

# ── 2. CALCULATE EVM METRICS ─────────────────────────────────────────────────

df['CPI']  = df['EV'] / df['AC']
df['SPI']  = df['EV'] / df['PV']
df['CV']   = df['EV'] - df['AC']
df['SV']   = df['EV'] - df['PV']
df['EAC']  = df['BAC'] / df['CPI']
df['VAC']  = df['BAC'] - df['EAC']

# Project-level totals
total_BAC = df['BAC'].sum()
total_PV  = df['PV'].sum()
total_EV  = df['EV'].sum()
total_AC  = df['AC'].sum()

project_CPI = total_EV / total_AC
project_SPI = total_EV / total_PV
project_CV  = total_EV - total_AC
project_SV  = total_EV - total_PV
project_EAC = total_BAC / project_CPI
project_VAC = total_BAC - project_EAC

# ── 3. PRINT SUMMARY TO TERMINAL ─────────────────────────────────────────────

print("\n" + "="*60)
print("  PROJECT EVM SUMMARY")
print("="*60)
print(f"  Budget at Completion (BAC):     £{total_BAC:>12,.0f}")
print(f"  Planned Value (PV):             £{total_PV:>12,.0f}")
print(f"  Earned Value (EV):              £{total_EV:>12,.0f}")
print(f"  Actual Cost (AC):               £{total_AC:>12,.0f}")
print("-"*60)
print(f"  Cost Performance Index (CPI):   {project_CPI:>12.3f}  {'✓ Under budget' if project_CPI >= 1 else '⚠ Over budget'}")
print(f"  Schedule Performance Index:     {project_SPI:>12.3f}  {'✓ Ahead of schedule' if project_SPI >= 1 else '⚠ Behind schedule'}")
print(f"  Cost Variance (CV):             £{project_CV:>12,.0f}")
print(f"  Schedule Variance (SV):         £{project_SV:>12,.0f}")
print(f"  Estimate at Completion (EAC):   £{project_EAC:>12,.0f}")
print(f"  Variance at Completion (VAC):   £{project_VAC:>12,.0f}")
print("="*60 + "\n")

# ── 4. BUILD DASHBOARD ────────────────────────────────────────────────────────

fig = plt.figure(figsize=(16, 10))
fig.patch.set_facecolor('#F5F8FC')
gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.45, wspace=0.35)

NAVY  = '#1B3A6B'
BLUE  = '#2E5FA3'
GREEN = '#2E7D32'
RED   = '#C62828'
AMBER = '#E65100'
LGREY = '#E8EEF6'

# ── Title ────────────────────────────────────────────────────────────────────
fig.text(0.5, 0.97, 'Infrastructure Project — EVM Performance Dashboard',
         ha='center', va='top', fontsize=16, fontweight='bold', color=NAVY)
fig.text(0.5, 0.935, f'BAC: £{total_BAC:,.0f}   |   Reporting Period: Current',
         ha='center', va='top', fontsize=10, color='#555555')

# ── KPI Cards (top row, 3 columns) ───────────────────────────────────────────
def kpi_card(ax, title, value, subtitle, color):
    ax.set_facecolor(LGREY)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    ax.text(0.5, 0.72, title, ha='center', va='center',
            fontsize=11, color='#444444', fontweight='bold')
    ax.text(0.5, 0.42, value, ha='center', va='center',
            fontsize=28, color=color, fontweight='bold')
    ax.text(0.5, 0.15, subtitle, ha='center', va='center',
            fontsize=9, color='#666666')
    for spine in ax.spines.values():
        spine.set_visible(False)

cpi_color = GREEN if project_CPI >= 1 else RED
spi_color = GREEN if project_SPI >= 1 else RED
vac_color = GREEN if project_VAC >= 0 else RED

ax1 = fig.add_subplot(gs[0, 0])
kpi_card(ax1, 'Cost Performance Index (CPI)',
         f'{project_CPI:.3f}',
         '✓ Under budget' if project_CPI >= 1 else '⚠ Over budget', cpi_color)

ax2 = fig.add_subplot(gs[0, 1])
kpi_card(ax2, 'Schedule Performance Index (SPI)',
         f'{project_SPI:.3f}',
         '✓ Ahead of schedule' if project_SPI >= 1 else '⚠ Behind schedule', spi_color)

ax3 = fig.add_subplot(gs[0, 2])
kpi_card(ax3, 'Variance at Completion (VAC)',
         f'£{project_VAC:,.0f}',
         '✓ Forecast under budget' if project_VAC >= 0 else '⚠ Forecast over budget', vac_color)

# ── Bar Chart: PV vs EV vs AC by task ────────────────────────────────────────
ax4 = fig.add_subplot(gs[1, 0:2])
x = range(len(df))
width = 0.25
bars1 = ax4.bar([i - width for i in x], df['PV']/1000, width, label='Planned Value (PV)', color=BLUE, alpha=0.85)
bars2 = ax4.bar(x, df['EV']/1000, width, label='Earned Value (EV)', color=GREEN, alpha=0.85)
bars3 = ax4.bar([i + width for i in x], df['AC']/1000, width, label='Actual Cost (AC)', color=RED, alpha=0.85)
ax4.set_facecolor('#FAFCFF')
ax4.set_xlabel('Task', fontsize=10, color='#444444')
ax4.set_ylabel('Value (£ thousands)', fontsize=10, color='#444444')
ax4.set_title('PV vs EV vs AC by Task', fontsize=12, fontweight='bold', color=NAVY, pad=10)
ax4.set_xticks(list(x))
ax4.set_xticklabels(df['task_id'], fontsize=8)
ax4.legend(fontsize=9, loc='upper right')
ax4.spines['top'].set_visible(False)
ax4.spines['right'].set_visible(False)
ax4.yaxis.grid(True, alpha=0.4)
ax4.set_axisbelow(True)

# ── CPI by task horizontal bar ────────────────────────────────────────────────
ax5 = fig.add_subplot(gs[1, 2])
colors = [GREEN if c >= 1 else RED for c in df['CPI']]
bars = ax5.barh(df['task_name'], df['CPI'], color=colors, alpha=0.85, height=0.6)
ax5.axvline(x=1.0, color=NAVY, linewidth=1.5, linestyle='--', alpha=0.7)
ax5.set_facecolor('#FAFCFF')
ax5.set_xlabel('CPI', fontsize=10, color='#444444')
ax5.set_title('CPI by Task\n(>1.0 = under budget)', fontsize=11,
              fontweight='bold', color=NAVY, pad=10)
ax5.tick_params(axis='y', labelsize=7)
ax5.spines['top'].set_visible(False)
ax5.spines['right'].set_visible(False)
ax5.xaxis.grid(True, alpha=0.4)
ax5.set_axisbelow(True)
for bar, val in zip(bars, df['CPI']):
    ax5.text(bar.get_width() + 0.01, bar.get_y() + bar.get_height()/2,
             f'{val:.2f}', va='center', fontsize=7, color='#333333')

# ── Save ──────────────────────────────────────────────────────────────────────
plt.savefig('evm_dashboard_output.png', dpi=150, bbox_inches='tight',
            facecolor=fig.get_facecolor())
plt.show()
print("Dashboard saved as evm_dashboard_output.png")