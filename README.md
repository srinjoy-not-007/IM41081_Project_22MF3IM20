# Circular Construction Planning Simulation

This repository contains a compact set of Python implementations inspired by the paper **“Capital project planning for a circular economy”** by Benjamin Sanchez and Carl Haas (2018). The paper argues that conventional capital project planning is still dominated by a linear model, while more circular decision-making should compare **greenfield construction** with **adaptive reuse**, include **life-cycle thinking**, and support planning methods such as **selective disassembly**, **value recovery**, and improved **pre-project definition**.

This project turns those ideas into five practical tools:

1. deterministic comparison of greenfield construction vs adaptive reuse
2. Monte Carlo simulation under uncertainty
3. one-at-a-time sensitivity analysis
4. selective disassembly / salvage optimization demo
5. adaptive reuse PDRI assessor prototype

## Paper context

The paper highlights three major early-stage planning gaps:

- deciding between greenfield construction and adaptive reuse
- planning projects for closed-loop or circular construction
- optimizing the benefits of adaptive reuse

It also argues that current planning tools such as traditional PDRI approaches are insufficient for circular-economy decision-making unless they are revised to include adaptive reuse constraints, environmental impacts, selective disassembly, and value recovery.

## Repository structure

```text
circular-construction-sim/
├── README.md
├── requirements.txt
├── run_all.py
├── pdri_adaptive_reuse.py
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── models.py
│   ├── deterministic_model.py
│   ├── monte_carlo_simulation.py
│   ├── sensitivity_analysis.py
│   ├── disassembly_optimization.py
│   └── plotting.py
└── results/
```

## Environment setup

### Using conda

```bash
conda create -n circular-sim python=3.10
conda activate circular-sim
pip install -r requirements.txt
```

### Or with pip only

```bash
pip install -r requirements.txt
```

## How to run

### Run the full analysis suite

```bash
python run_all.py
```

### Run each implementation separately

```bash
python -m src.deterministic_model
python -m src.monte_carlo_simulation
python -m src.sensitivity_analysis
python -m src.disassembly_optimization
python pdri_adaptive_reuse.py
```

## Implementation details

## 1. Deterministic comparison

This module compares one baseline greenfield scenario with one adaptive reuse scenario. It is useful for showing the basic circular-economy tradeoff discussed in the paper: adaptive reuse can reduce material extraction and carbon impact, but may increase labor, disassembly, and planning complexity.

Typical outputs include:

- total project cost
- total carbon emissions
- monetized carbon cost
- direct cost difference between options

## 2. Monte Carlo simulation

This module models uncertainty in early project planning. Instead of assuming that material cost, labor, carbon, salvage, and disassembly values are fixed, it samples them repeatedly across many scenarios.

This reflects the paper’s point that adaptive reuse decisions should not rely only on intuition. A simulation-based approach helps test how robust a decision is under uncertainty.

Typical outputs include:

- average greenfield cost and carbon
- average adaptive reuse cost and carbon
- probability adaptive reuse is cheaper
- probability adaptive reuse has lower carbon
- histogram and scatter plots saved to `results/`

## 3. Sensitivity analysis

This module changes one variable at a time while keeping others fixed. It shows which assumptions matter most.

Parameters tested in the current implementation:

- carbon price
- salvage value
- disassembly cost
- reuse labor cost

This is useful because the paper emphasizes that circular planning depends heavily on how value recovery and environmental impacts are treated.

## 4. Selective disassembly optimization demo

The paper explicitly identifies **selective disassembly planning** as a needed planning method for adaptive reuse projects. This module demonstrates that idea using a simple recovery-selection model.

It ranks or selects building components such as steel beams, façade panels, and mechanical equipment based on:

- recovery cost
- reuse or resale value
- carbon benefit
- risk penalty

The result is a practical example of how a project team could prioritize recoverable building elements in a circular project.

## 5. Adaptive Reuse PDRI Assessor

This script is a lightweight interactive prototype based on the paper’s discussion of how the traditional PDRI framework should be revised for adaptive reuse. It scores a project on a 1–5 scale across four circular-economy-oriented categories:

1. **Basis of Project Decision**
2. **Basis of Design**
3. **Recovery of Value**
4. **Execution Approach**

A lower total score indicates a more complete and lower-risk project definition.

### How to run the PDRI assessor

```bash
python pdri_adaptive_reuse.py
```

You will be prompted to enter a project name and then score each planning element.

## Current results

The following results were generated by running `python run_all.py` on the current version of the repository.

### Deterministic comparison

| option | total_cost | carbon_tonnes | carbon_cost |
|---|---:|---:|---:|
| greenfield | 9020.0 | 140.0 | 7000.0 |
| adaptive_reuse | 5730.0 | 75.0 | 3750.0 |

Comparison summary:

| metric | greenfield | adaptive_reuse | adaptive_minus_greenfield |
|---|---:|---:|---:|
| total_cost | 9020.0 | 5730.0 | -3290.0 |
| carbon_tonnes | 140.0 | 75.0 | -65.0 |
| carbon_cost | 7000.0 | 3750.0 | -3250.0 |
| delay_cost | 120.0 | 170.0 | 50.0 |

Interpretation: under the current base-case assumptions, adaptive reuse is both cheaper and lower-carbon than greenfield construction.

### Monte Carlo simulation

| metric | value |
|---|---:|
| avg_greenfield_cost | 9155.823926 |
| avg_adaptive_reuse_cost | 5897.701598 |
| avg_greenfield_carbon | 141.667465 |
| avg_adaptive_reuse_carbon | 76.698128 |
| prob_reuse_cheaper | 1.000000 |
| prob_reuse_lower_carbon | 1.000000 |

Interpretation: with the current parameter assumptions, adaptive reuse outperforms greenfield construction in every simulated cost and carbon comparison. This means the present demo assumptions strongly favor reuse. For this project submission, that is acceptable because the goal is to demonstrate the implementation of the decision framework rather than calibrate it to a specific real-world case.

### Sensitivity analysis

#### Carbon price

| carbon_price | cost_diff_ar_minus_gc |
|---|---:|
| 0 | -40.0 |
| 10 | -690.0 |
| 20 | -1340.0 |
| 30 | -1990.0 |
| 40 | -2640.0 |

Interpretation: as carbon price rises, adaptive reuse becomes increasingly attractive because it carries lower carbon emissions.

#### Salvage value

| salvage_value | cost_diff_ar_minus_gc |
|---|---:|
| 0 | -3170.0 |
| 20 | -3190.0 |
| 40 | -3210.0 |
| 60 | -3230.0 |
| 80 | -3250.0 |

Interpretation: higher salvage value increases the financial benefit of adaptive reuse.

#### Disassembly cost

| disassembly_cost | cost_diff_ar_minus_gc |
|---|---:|
| 50 | -3420.0 |
| 75 | -3395.0 |
| 100 | -3370.0 |
| 125 | -3345.0 |
| 150 | -3320.0 |

Interpretation: higher disassembly cost reduces the cost advantage of adaptive reuse, but under the current assumptions reuse still remains favorable.

#### Reuse labor cost

| reuse_labor_cost | cost_diff_ar_minus_gc |
|---|---:|
| 700 | -3540.0 |
| 750 | -3490.0 |
| 800 | -3440.0 |
| 850 | -3390.0 |
| 900 | -3340.0 |

Interpretation: adaptive reuse is sensitive to higher labor demands, which is consistent with the paper’s argument that reuse shifts value away from raw materials and toward skilled labor.

### Selective disassembly optimization demo

Best recovery selection:

| selection | recovery_cost | reuse_value | carbon_benefit | risk_penalty | objective |
|---|---:|---:|---:|---:|---:|
| Structural steel beams, Facade panels, Raised floor system | 295 | 550 | 77 | 50 | 4055.0 |

Component ranking:

| name | individual_objective | recovery_cost | resale_or_reuse_value | carbon_benefit | risk_penalty |
|---|---:|---:|---:|---:|---:|
| Structural steel beams | 2120.0 | 120 | 260 | 40 | 20 |
| Facade panels | 1142.0 | 90 | 150 | 22 | 18 |
| Mechanical equipment | 940.0 | 140 | 210 | 18 | 30 |
| Raised floor system | 793.0 | 85 | 140 | 15 | 12 |
| Interior doors | 430.0 | 35 | 70 | 8 | 5 |
| Lighting fixtures | 316.0 | 25 | 45 | 6 | 4 |

Interpretation: the optimization demo identifies high-value recoverable components and provides a simple example of planning for material recovery before demolition or redevelopment.

## Notes and limitations

- The numerical values in this repository are demonstration assumptions, not a validated case study.
- The PDRI assessor is a prototype and uses an unweighted 1–5 scale.
- The paper itself notes that further research is needed to determine robust weights and better decision methods for adaptive reuse planning.
- This project is best understood as a software translation of the paper’s framework into simple decision-support tools.

## Suggested GitHub repository title

`circular-construction-planning-simulation`

## Reference

Sanchez, B., & Haas, C. (2018). *Capital project planning for a circular economy*. Construction Management and Economics, 36(6), 303–312. DOI: 10.1080/01446193.2018.1435895
