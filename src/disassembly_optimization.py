from itertools import combinations
import pandas as pd

from .config import RECOVERABLE_COMPONENTS, RECOVERY_BUDGET, CARBON_PRICE_BASE, RESULTS_DIR


def component_objective(component: dict, carbon_price: float) -> float:
    return (
        component["resale_or_reuse_value"]
        - component["recovery_cost"]
        - component["risk_penalty"]
        + component["carbon_benefit"] * carbon_price
    )


def run_disassembly_demo(save_outputs: bool = True) -> pd.DataFrame:
    best_selection = None
    best_objective = float("-inf")
    rows = []

    n = len(RECOVERABLE_COMPONENTS)
    for r in range(n + 1):
        for combo in combinations(RECOVERABLE_COMPONENTS, r):
            total_cost = sum(c["recovery_cost"] for c in combo)
            if total_cost > RECOVERY_BUDGET:
                continue

            total_value = sum(c["resale_or_reuse_value"] for c in combo)
            total_carbon_benefit = sum(c["carbon_benefit"] for c in combo)
            total_risk_penalty = sum(c["risk_penalty"] for c in combo)
            objective = total_value - total_cost - total_risk_penalty + total_carbon_benefit * CARBON_PRICE_BASE
            names = ", ".join(c["name"] for c in combo) if combo else "None"

            rows.append(
                {
                    "selection": names,
                    "recovery_cost": total_cost,
                    "reuse_value": total_value,
                    "carbon_benefit": total_carbon_benefit,
                    "risk_penalty": total_risk_penalty,
                    "objective": objective,
                }
            )

            if objective > best_objective:
                best_objective = objective
                best_selection = rows[-1]

    all_df = pd.DataFrame(rows).sort_values(by="objective", ascending=False)
    best_df = pd.DataFrame([best_selection])

    component_scores = pd.DataFrame(
        [
            {
                "name": c["name"],
                "individual_objective": component_objective(c, CARBON_PRICE_BASE),
                **c,
            }
            for c in RECOVERABLE_COMPONENTS
        ]
    ).sort_values(by="individual_objective", ascending=False)

    print("Best recovery selection:")
    print(best_df)
    print("\nComponent ranking:")
    print(component_scores)

    if save_outputs:
        all_df.to_csv(RESULTS_DIR / "disassembly_all_feasible_selections.csv", index=False)
        best_df.to_csv(RESULTS_DIR / "disassembly_best_selection.csv", index=False)
        component_scores.to_csv(RESULTS_DIR / "disassembly_component_scores.csv", index=False)

    return best_df


if __name__ == "__main__":
    run_disassembly_demo(save_outputs=True)
