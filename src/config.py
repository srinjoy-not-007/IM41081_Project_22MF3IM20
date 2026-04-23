from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RESULTS_DIR = BASE_DIR / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

RANDOM_SEED = 42
SIMULATIONS = 10000

CARBON_PRICE_BASE = 50.0
SUSTAINABILITY_WEIGHT = 1.0

BASELINE_INPUTS = {
    "greenfield": {
        "material_cost": 1200.0,
        "labor_cost": 700.0,
        "carbon_tonnes": 140.0,
        "delay_cost": 120.0,
    },
    "adaptive_reuse": {
        "material_cost": 800.0,
        "labor_cost": 950.0,
        "disassembly_cost": 180.0,
        "salvage_value": 120.0,
        "carbon_tonnes": 75.0,
        "delay_cost": 170.0,
    },
}

MONTE_CARLO_DISTRIBUTIONS = {
    "greenfield": {
        "material_cost": (1000.0, 1200.0, 1450.0),
        "labor_cost": (550.0, 700.0, 900.0),
        "carbon_tonnes": (110.0, 140.0, 175.0),
        "delay_cost": (60.0, 120.0, 240.0),
    },
    "adaptive_reuse": {
        "material_cost": (650.0, 800.0, 980.0),
        "labor_cost": (800.0, 950.0, 1200.0),
        "disassembly_cost": (100.0, 180.0, 320.0),
        "salvage_value": (50.0, 120.0, 220.0),
        "carbon_tonnes": (50.0, 75.0, 105.0),
        "delay_cost": (80.0, 170.0, 350.0),
    },
}

SENSITIVITY_RANGES = {
    "carbon_price": list(range(0, 201, 10)),
    "salvage_value": list(range(0, 301, 20)),
    "disassembly_cost": list(range(50, 401, 25)),
    "reuse_labor_cost": list(range(700, 1401, 50)),
}

RECOVERABLE_COMPONENTS = [
    {
        "name": "Structural steel beams",
        "recovery_cost": 120,
        "resale_or_reuse_value": 260,
        "carbon_benefit": 40,
        "risk_penalty": 20,
    },
    {
        "name": "Facade panels",
        "recovery_cost": 90,
        "resale_or_reuse_value": 150,
        "carbon_benefit": 22,
        "risk_penalty": 18,
    },
    {
        "name": "Mechanical equipment",
        "recovery_cost": 140,
        "resale_or_reuse_value": 210,
        "carbon_benefit": 18,
        "risk_penalty": 30,
    },
    {
        "name": "Interior doors",
        "recovery_cost": 35,
        "resale_or_reuse_value": 70,
        "carbon_benefit": 8,
        "risk_penalty": 5,
    },
    {
        "name": "Lighting fixtures",
        "recovery_cost": 25,
        "resale_or_reuse_value": 45,
        "carbon_benefit": 6,
        "risk_penalty": 4,
    },
    {
        "name": "Raised floor system",
        "recovery_cost": 85,
        "resale_or_reuse_value": 140,
        "carbon_benefit": 15,
        "risk_penalty": 12,
    },
]

RECOVERY_BUDGET = 300
