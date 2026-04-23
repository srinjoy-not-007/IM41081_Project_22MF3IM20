from typing import Dict
import numpy as np
import pandas as pd

from .config import MONTE_CARLO_DISTRIBUTIONS, CARBON_PRICE_BASE, RANDOM_SEED, SIMULATIONS, RESULTS_DIR
from .plotting import save_histogram, save_scatter


def triangular_sample(triple, size: int) -> np.ndarray:
    left, mode, right = triple
    return np.random.triangular(left, mode, right, size)


def generate_option_samples(option_name: str, size: int) -> Dict[str, np.ndarray]:
    config = MONTE_CARLO_DISTRIBUTIONS[option_name]
    return {key: triangular_sample(value, size=size) for key, value in config.items()}


def run_monte_carlo_analysis(save_outputs: bool = True) -> pd.DataFrame:
    np.random.seed(RANDOM_SEED)

    gc = generate_option_samples("greenfield", SIMULATIONS)
    ar = generate_option_samples("adaptive_reuse", SIMULATIONS)

    gc_total_cost = (
        gc["material_cost"]
        + gc["labor_cost"]
        + gc["delay_cost"]
        + gc["carbon_tonnes"] * CARBON_PRICE_BASE
    )

    ar_total_cost = (
        ar["material_cost"]
        + ar["labor_cost"]
        + ar["disassembly_cost"]
        + ar["delay_cost"]
        - ar["salvage_value"]
        + ar["carbon_tonnes"] * CARBON_PRICE_BASE
    )

    cost_diff = ar_total_cost - gc_total_cost
    carbon_diff = ar["carbon_tonnes"] - gc["carbon_tonnes"]

    results_df = pd.DataFrame(
        {
            "gc_total_cost": gc_total_cost,
            "ar_total_cost": ar_total_cost,
            "gc_carbon_tonnes": gc["carbon_tonnes"],
            "ar_carbon_tonnes": ar["carbon_tonnes"],
            "cost_diff_ar_minus_gc": cost_diff,
            "carbon_diff_ar_minus_gc": carbon_diff,
            "reuse_cheaper": ar_total_cost < gc_total_cost,
            "reuse_lower_carbon": ar["carbon_tonnes"] < gc["carbon_tonnes"],
        }
    )

    summary = pd.DataFrame(
        {
            "metric": [
                "avg_greenfield_cost",
                "avg_adaptive_reuse_cost",
                "avg_greenfield_carbon",
                "avg_adaptive_reuse_carbon",
                "prob_reuse_cheaper",
                "prob_reuse_lower_carbon",
            ],
            "value": [
                float(np.mean(gc_total_cost)),
                float(np.mean(ar_total_cost)),
                float(np.mean(gc["carbon_tonnes"])),
                float(np.mean(ar["carbon_tonnes"])),
                float(np.mean(ar_total_cost < gc_total_cost)),
                float(np.mean(ar["carbon_tonnes"] < gc["carbon_tonnes"])),
            ],
        }
    )

    print(summary)

    if save_outputs:
        results_df.to_csv(RESULTS_DIR / "monte_carlo_raw_results.csv", index=False)
        summary.to_csv(RESULTS_DIR / "monte_carlo_summary.csv", index=False)

        save_histogram(
            cost_diff,
            title="Monte Carlo Cost Difference (Adaptive Reuse - Greenfield)",
            xlabel="Cost Difference",
            output_path=RESULTS_DIR / "monte_carlo_cost_difference_histogram.png",
        )
        save_histogram(
            carbon_diff,
            title="Monte Carlo Carbon Difference (Adaptive Reuse - Greenfield)",
            xlabel="Carbon Difference (tCO2e)",
            output_path=RESULTS_DIR / "monte_carlo_carbon_difference_histogram.png",
        )
        save_scatter(
            results_df["cost_diff_ar_minus_gc"],
            results_df["carbon_diff_ar_minus_gc"],
            title="Cost vs Carbon Difference Across Simulations",
            xlabel="Cost Difference (AR - GC)",
            ylabel="Carbon Difference (AR - GC)",
            output_path=RESULTS_DIR / "monte_carlo_cost_vs_carbon_scatter.png",
        )

    return summary


if __name__ == "__main__":
    run_monte_carlo_analysis(save_outputs=True)
