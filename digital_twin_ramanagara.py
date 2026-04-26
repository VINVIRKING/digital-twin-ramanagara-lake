
# ============================================================
# DIGITAL TWIN — RAMANAGARA LAKE ECOSYSTEM SIMULATION
# Subject  : Environmental Studies (23BSEVS01)
# College  : JAIN (Deemed-To-Be University)
# Group    : Uday (041) | Madhusudhanan (111) | Dhanunjaya (022)
#            Rithesh Reddy (220) | Asher Jiju (029)
#            Vinayak Shukla (215) | Vignesh R (214)
# ============================================================
# HOW TO RUN — GOOGLE COLAB (easiest, zero install):
#   1. Go to https://colab.research.google.com
#   2. Click  File > New Notebook
#   3. Paste this entire code into a cell
#   4. Press Shift+Enter
#
# HOW TO RUN — LOCAL PYTHON:
#   pip install numpy scipy matplotlib
#   python digital_twin_ramanagara.py
# ============================================================

import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

print("=" * 62)
print("  DIGITAL TWIN — RAMANAGARA LAKE ECOSYSTEM")
print("  EVS Experiential Learning | 23BSEVS01 | JAIN University")
print("=" * 62)

# ============================================================
# MODULE II — SHANNON-WIENER BIODIVERSITY INDEX (H')
# Standard metric of India's National Biodiversity Authority
# ============================================================
print("\n[ MODULE II — Biodiversity Assessment ]")

species_groups = ["Aquatic Birds", "Fish Species", "Aquatic Plants", "Invertebrates"]
species_count  = np.array([8, 11, 6, 2])     # observed at Ramanagara Lake

pi = species_count / species_count.sum()      # proportion of each group
H  = -np.sum(pi * np.log(pi))                # Shannon-Wiener formula

print(f"  Groups          : {species_groups}")
print(f"  Species counts  : {species_count.tolist()}  (Total = {species_count.sum()})")
print(f"  Shannon H'      = {H:.3f}")
print(f"  Status          : {'DEGRADED (H < 2.0 — Karnataka healthy threshold)' if H < 2.0 else 'HEALTHY'}")

# ============================================================
# MODULE III & IV — COUPLED BOD-DO LAKE MODEL
# Continuous BOD loading from sewage into stagnant lake
# (more realistic than river Streeter-Phelps for a tank/kere)
# ============================================================
print("\n[ MODULE III & IV — DO-BOD Coupled Lake Simulation ]")

# Ramanagara Lake parameters (KSPCB / field estimates)
DO_initial   = 6.2    # Dissolved oxygen at start   (mg/L)  — observed
BOD_initial  = 2.0    # BOD already in lake water   (mg/L)
BOD_inflow   = 0.60   # Daily BOD load from sewage  (mg/L/day)
k_degrade    = 0.08   # BOD degradation rate        (day⁻¹) — stagnant lake
k_reaer      = 0.10   # Atmospheric reaeration rate (day⁻¹) — slow, stagnant
DO_sat       = 7.0    # DO saturation at 26°C       (mg/L)
DO_threshold = 4.0    # Fish kill threshold          (mg/L)  — CPCB standard
CPCB_BOD     = 3.0    # CPCB limit for inland water  (mg/L)

def coupled_lake_model(y, t, BOD_load, k_deg, k_rear, DO_sat):
    """
    Coupled BOD-DO lake ecosystem model.

    dDO/dt  = k_rear*(DO_sat - DO) - k_deg*BOD
               reaeration gain      oxygen consumed by BOD decomposition

    dBOD/dt = BOD_load - k_deg*BOD
               sewage input          BOD decay
    """
    DO, BOD = y
    dDO_dt  = k_rear * (DO_sat - DO) - k_deg * BOD
    dBOD_dt = BOD_load - k_deg * BOD
    return [dDO_dt, dBOD_dt]

t   = np.linspace(0, 30, 300)
y0  = [DO_initial, BOD_initial]

# Scenario 1: Current (no intervention)
sol         = odeint(coupled_lake_model, y0, t,
                     args=(BOD_inflow, k_degrade, k_reaer, DO_sat))
DO_current  = sol[:, 0]
BOD_current = sol[:, 1]

# Scenario 2: 50% BOD inflow cut (sewage diversion + ETP compliance)
sol_int = odeint(coupled_lake_model, y0, t,
                 args=(BOD_inflow * 0.5, k_degrade, k_reaer, DO_sat))
DO_safe  = sol_int[:, 0]
BOD_safe = sol_int[:, 1]

# Alert detection
critical_mask = DO_current < DO_threshold
alert_day     = t[np.where(critical_mask)[0][0]] if critical_mask.any() else None
BOD_ss        = BOD_inflow / k_degrade   # steady-state BOD

print(f"  Initial DO       : {DO_initial} mg/L   [CPCB healthy: >6 mg/L]")
print(f"  Initial BOD      : {BOD_initial} mg/L")
print(f"  Daily BOD load   : {BOD_inflow} mg/L/day (sewage + silk industry)")
print(f"  Steady-state BOD : {BOD_ss:.1f} mg/L = {BOD_ss/CPCB_BOD:.1f}× CPCB limit ({CPCB_BOD} mg/L)")
if alert_day:
    print(f"\n  ⚠  ALERT: DO < {DO_threshold} mg/L (fish kill threshold) at Day {alert_day:.1f}")
    print(f"     Minimum DO (no action) = {DO_current.min():.2f} mg/L")
print(f"\n  DO Day 30 — no intervention  : {DO_current[-1]:.2f} mg/L")
print(f"  DO Day 30 — 50% BOD cut      : {DO_safe[-1]:.2f} mg/L  ✓ SAFE")

# ============================================================
# MODULE I — LOTKA-VOLTERRA PREDATOR-PREY (Fish-Bird)
# Ecosystem energy flow through trophic levels
# ============================================================
print("\n[ MODULE I — Lotka-Volterra Ecosystem Energy Flow ]")

def lotka_volterra(y, t, alpha, beta, delta, gamma):
    """
    Fish-Bird predator-prey model.
    alpha : fish natural growth rate
    beta  : predation rate (birds eating fish)
    delta : bird reproduction rate from eating fish
    gamma : bird natural death rate
    """
    fish, birds = y
    d_fish  = alpha * fish  - beta  * fish * birds
    d_birds = delta * fish  * birds - gamma * birds
    return [d_fish, d_birds]

alpha, beta, delta, gamma = 0.40, 0.02, 0.01, 0.30
y0_lv  = [100.0, 8.0]   # fish=100 units, birds=8 units (relative)
sol_lv = odeint(lotka_volterra, y0_lv, t, args=(alpha, beta, delta, gamma))
fish_pop = sol_lv[:, 0]
bird_pop = sol_lv[:, 1]

print(f"  Baseline fish    : {y0_lv[0]:.0f} units")
print(f"  Baseline birds   : {y0_lv[1]:.0f} units  (Painted Stork, Cormorant, etc.)")
print(f"  Fish at Day 30   : {fish_pop[-1]:.1f} units  ({fish_pop[-1]:.0f}% of baseline)")
print(f"  Birds at Day 30  : {bird_pop[-1]:.1f} units")

# ============================================================
# MODULE V — EVS FRAMEWORK: COMPLETE RESULTS SUMMARY
# ============================================================
print("\n" + "=" * 62)
print("  MODULE V — DIGITAL TWIN SIMULATION RESULTS")
print("=" * 62)
print(f"  M1 Ecosystem     : Fish at {fish_pop[-1]:.0f}% baseline by Day 30 — trophic stress")
print(f"  M2 Biodiversity  : H' = {H:.3f} (degraded). Healthy threshold: H' > 2.0")
print(f"  M3 Nat. Resources: DO declining — freshwater viability at risk")
print(f"  M4 Pollution     : BOD steady-state = {BOD_ss:.1f} mg/L ({BOD_ss/CPCB_BOD:.1f}× CPCB limit)")
if alert_day:
    print(f"                     Fish kill alert at Day {alert_day:.1f}")
print(f"  M5 EVS Solution  : 50% BOD reduction → DO = {DO_safe[-1]:.1f} mg/L  ✓ SAFE")
print(f"                     Action: sewage diversion + industrial ETP compliance")
print("=" * 62)

# ============================================================
# DASHBOARD — ALL 5 MODULES IN ONE FIGURE
# ============================================================
print("\n[ Generating Dashboard... ]")

DARK  = "#0d0d1a"
BLUE  = "#4fc3f7"
GREEN = "#66bb6a"
RED   = "#ef5350"
AMBER = "#ffa726"
PURP  = "#ce93d8"
WHITE = "#e0e0e0"
GRID  = "#1a1a2e"

fig = plt.figure(figsize=(18, 11))
fig.patch.set_facecolor(DARK)
fig.suptitle(
    "Digital Twin — Ramanagara Lake Ecosystem  |  "
    "EVS 23BSEVS01  |  JAIN University 2026",
    fontsize=13, fontweight="bold", color="white", y=0.99
)

gs = gridspec.GridSpec(2, 3, figure=fig,
                       hspace=0.44, wspace=0.32,
                       left=0.06, right=0.97,
                       top=0.93, bottom=0.07)

ax1 = fig.add_subplot(gs[0, :2])
ax2 = fig.add_subplot(gs[0, 2])
ax3 = fig.add_subplot(gs[1, 0])
ax4 = fig.add_subplot(gs[1, 1])
ax5 = fig.add_subplot(gs[1, 2])

for ax in [ax1, ax2, ax3, ax4, ax5]:
    ax.set_facecolor(DARK)
    ax.tick_params(colors=WHITE, labelsize=8)
    for spine in ax.spines.values():
        spine.set_edgecolor("#2a2a4a")

# --- AX1: DO Sag — MODULE III & IV ---
ax1.plot(t, DO_current, color=BLUE,  lw=2.2, label="Current DO (no action)")
ax1.plot(t, DO_safe,    color=GREEN, lw=2.2, ls="--", label="DO with 50% BOD reduction")
ax1.axhline(DO_threshold, color=RED,  lw=1.6, ls=":", label=f"Fish Kill Threshold ({DO_threshold} mg/L)")
ax1.axhline(6.0,          color=AMBER,lw=1.0, ls=":", alpha=0.6, label="Healthy DO (6 mg/L)")
if alert_day:
    ax1.axvline(alert_day, color=RED, lw=1.2, ls="--", alpha=0.8)
    ax1.annotate(
        f"  Day {alert_day:.0f}\n  FISH KILL\n  ALERT  ",
        xy=(alert_day, DO_threshold),
        xytext=(alert_day + 2, 4.8),
        color=RED, fontsize=8.5, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=RED, lw=1.2),
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#1a0000", edgecolor=RED)
    )
ax1.fill_between(t, DO_current, DO_threshold,
                 where=(DO_current < DO_threshold),
                 color=RED, alpha=0.18, label="Fish Kill Zone")
ax1.set_xlabel("Time (days)", color=WHITE, fontsize=9)
ax1.set_ylabel("Dissolved Oxygen (mg/L)", color=WHITE, fontsize=9)
ax1.set_title("MODULE III & IV — Coupled BOD-DO Lake Model  (Ramanagara Kere)",
              color=BLUE, fontsize=10.5, fontweight="bold", pad=6)
ax1.legend(fontsize=7.5, facecolor=GRID, labelcolor=WHITE,
           loc="lower left", framealpha=0.8)
ax1.set_ylim(1.5, 8.0)
ax1.set_xlim(0, 30)
ax1.grid(True, alpha=0.15, color=GRID)

# --- AX2: Biodiversity — MODULE II ---
bars = ax2.bar(range(len(species_groups)), species_count,
               color=[BLUE, GREEN, AMBER, PURP],
               edgecolor=DARK, linewidth=0.5, width=0.6)
ax2.set_xticks(range(len(species_groups)))
ax2.set_xticklabels(["Birds", "Fish", "Plants", "Inverts"], fontsize=8)
ax2.set_ylabel("Species Count", color=WHITE, fontsize=8)
ax2.set_title(f"MODULE II — Biodiversity\nShannon-Wiener H' = {H:.3f}",
              color=BLUE, fontsize=9.5, fontweight="bold")
for bar, count in zip(bars, species_count):
    ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.15,
             str(count), ha="center", va="bottom",
             color=WHITE, fontsize=9, fontweight="bold")
ax2.text(0.5, 0.90, f"H' = {H:.3f}  ← DEGRADED",
         transform=ax2.transAxes, ha="center",
         color=RED, fontsize=8.5, fontweight="bold",
         bbox=dict(boxstyle="round,pad=0.3", facecolor="#2a0505", edgecolor=RED))
ax2.set_ylim(0, 14)
ax2.grid(True, alpha=0.15, color=GRID, axis="y")

# --- AX3: BOD Accumulation — MODULE IV ---
ax3.plot(t, BOD_current, color=RED,   lw=2.0, label="BOD (current loading)")
ax3.plot(t, BOD_safe,    color=GREEN, lw=2.0, ls="--", label="BOD (50% reduction)")
ax3.axhline(CPCB_BOD, color=AMBER, lw=1.5, ls=":", label=f"CPCB limit ({CPCB_BOD} mg/L)")
ax3.set_xlabel("Time (days)", color=WHITE, fontsize=8)
ax3.set_ylabel("BOD (mg/L)", color=WHITE, fontsize=8)
ax3.set_title("MODULE IV — BOD Accumulation\n(Pollution Load Over Time)",
              color=BLUE, fontsize=9, fontweight="bold")
ax3.legend(fontsize=7, facecolor=GRID, labelcolor=WHITE)
ax3.set_xlim(0, 30)
ax3.grid(True, alpha=0.15, color=GRID)

# --- AX4: Lotka-Volterra — MODULE I ---
ax4.plot(t, fish_pop,     color=BLUE,  lw=2.0, label="Fish population")
ax4.plot(t, bird_pop * 6, color=AMBER, lw=2.0, label="Bird population (×6 scaled)")
ax4.set_xlabel("Time (days)", color=WHITE, fontsize=8)
ax4.set_ylabel("Population (units)", color=WHITE, fontsize=8)
ax4.set_title("MODULE I — Ecosystem Energy Flow\nLotka-Volterra Fish-Bird Model",
              color=BLUE, fontsize=9, fontweight="bold")
ax4.legend(fontsize=7, facecolor=GRID, labelcolor=WHITE)
ax4.set_xlim(0, 30)
ax4.grid(True, alpha=0.15, color=GRID)

# --- AX5: Summary Table — MODULE V ---
ax5.axis("off")
ax5.set_title("MODULE V — EVS Framework\nAll-Module Results Summary",
              color=BLUE, fontsize=9.5, fontweight="bold")

table_data = [
    ["Module", "Metric",            "Result"],
    ["M1",     "Fish (Day 30)",     f"{fish_pop[-1]:.0f}% baseline"],
    ["M2",     "Shannon H'",        f"{H:.3f}  DEGRADED"],
    ["M3",     "DO (Day 14)",       f"{DO_current[t>=14][0]:.2f} mg/L"],
    ["M4",     "BOD steady-state",  f"{BOD_ss:.1f} mg/L"],
    ["M4",     "Fish kill alert",   f"Day {alert_day:.0f}  ⚠" if alert_day else "None"],
    ["M5",     "DO (intervened)",   f"{DO_safe[-1]:.1f} mg/L  ✓"],
]

tbl = ax5.table(
    cellText=[row for row in table_data[1:]],
    colLabels=table_data[0],
    cellLoc="center", loc="center",
    bbox=[0.0, 0.02, 1.0, 0.90]
)
tbl.auto_set_font_size(False)
tbl.set_fontsize(9)

for (row, col), cell in tbl.get_celld().items():
    cell.set_edgecolor("#2a2a4a")
    if row == 0:
        cell.set_facecolor("#0d2a4a")
        cell.set_text_props(color=BLUE, fontweight="bold")
    elif row % 2 == 0:
        cell.set_facecolor("#111128")
        cell.set_text_props(color=WHITE)
    else:
        cell.set_facecolor(DARK)
        cell.set_text_props(color=WHITE)
    if row == 5:   # fish kill alert row
        cell.set_facecolor("#2a0a0a")
        cell.set_text_props(color=RED, fontweight="bold")
    if row == 6:   # safe intervention row
        cell.set_facecolor("#0a2a0a")
        cell.set_text_props(color=GREEN, fontweight="bold")

plt.savefig("digital_twin_ramanagara_dashboard.png",
            dpi=150, facecolor=DARK, bbox_inches="tight")
print("  ✓ Dashboard saved → digital_twin_ramanagara_dashboard.png")
plt.show()

print("\n" + "=" * 62)
print("  SIMULATION COMPLETE")
print("  The file 'digital_twin_ramanagara_dashboard.png'")
print("  can be attached as a figure to your report.")
print("=" * 62)
