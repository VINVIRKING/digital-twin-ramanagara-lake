# 🌊 Digital Twin — Ramanagara Lake Ecosystem

**Experiential Learning Project | Environmental Studies (23BSEVS01)**
**JAIN (Deemed-To-Be University) | B.Tech CSE Section D | 2026**

---

## 📌 About

A computational **Digital Twin** of Ramanagara Lake (Ramanagara Kere),
Ramanagara District, Karnataka — built to predict real-time pollution
impact on the freshwater ecosystem using Python ODE simulation.

The same Digital Twin methodology is used in NASA, smart cities,
and industrial systems. This project applies it to a local lake
for the first time at undergraduate level.

---

## 🔬 All 5 EVS Modules Applied

| Module | Technique | Result |
|--------|-----------|--------|
| M1 — Ecosystem | Lotka-Volterra Fish-Bird ODE | Fish at 3% baseline by Day 30 |
| M2 — Biodiversity | Shannon-Wiener H' Index | H' = 1.253 — DEGRADED |
| M3 — Natural Resources | Freshwater viability model | DO declining — at risk |
| M4 — Pollution | Coupled BOD-DO Lake Model | BOD = 7.5 mg/L (2.5× CPCB limit) |
| M5 — EVS Framework | Python alert dashboard | Fish kill alert at Day 14 ⚠️ |

---

## ⚠️ Key Results

- **Current DO:** 6.2 mg/L (just above safe)
- **BOD load:** 7.5 mg/L — **2.5× the CPCB legal limit of 3 mg/L**
- **Fish kill alert:** DO drops below 4.0 mg/L at **Day 14**
- **Biodiversity H':** 1.253 (healthy threshold = 2.0)
- **With 50% BOD reduction:** DO recovers to 4.4 mg/L ✅ SAFE

---

## 📊 Dashboard Output

![Digital Twin Dashboard](digital_twin_ramanagara_dashboard.png)

---

## 🚀 Run It Yourself

### Option 1 — Google Colab (zero install)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1Jci7MoeBKJ3PXVzFR4lQp3T0QgqNrtXt)

### Option 2 — Local Python
```bash
pip install numpy scipy matplotlib
python digital_twin_ramanagara.py
```

---

## 📐 Equations Used

**Coupled BOD-DO Lake Model:**

dDO/dt  = k_reaer × (DO_sat − DO) − k_degrade × BOD
dBOD/dt = BOD_inflow − k_degrade × BOD

**Shannon-Wiener Biodiversity Index:**
H' = −Σ (pᵢ × ln pᵢ)    →    H' = 1.253

**Lotka-Volterra Predator-Prey (Fish-Bird):**
dFish/dt  = α×Fish − β×Fish×Birds
dBirds/dt = δ×Fish×Birds − γ×Birds
