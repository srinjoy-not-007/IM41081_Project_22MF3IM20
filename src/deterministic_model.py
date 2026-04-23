import pandas as pd

from .config import BASELINE_INPUTS, CARBON_PRICE_BASE, RESULTS_DIR
from .models import GreenfieldProject, AdaptiveReuseProject


def run_deterministic_analysis(save_outputs: bool = True) -> pd.DataFrame:
    gc = GreenfieldProject(**BASELINE_INPUTS["greenfield"])
    ar = AdaptiveReuseProject(**BASELINE_INPUTS["adaptive_reuse"])

    gc_dict = gc.to_dict(CARBON_PRICE_BASE)
    ar_dict = ar.to_dict(CARBON_PRICE_BASE)

    df = pd.DataFrame([gc_dict, ar_dict])
    comparison = {
        "metric": [
            "total_cost",
            "carbon_tonnes",
            "carbon_cost",
            "delay_cost",
        ],
        "greenfield": [
            gc_dict["total_cost"],
            gc_dict["carbon_tonnes"],
            gc_dict["carbon_cost"],
            gc_dict["delay_cost"],
        ],
        "adaptive_reuse": [
            ar_dict["total_cost"],
            ar_dict["carbon_tonnes"],
            ar_dict["carbon_cost"],
            ar_dict["delay_cost"],
        ],
    }
    comparison_df = pd.DataFrame(comparison)
    comparison_df["adaptive_minus_greenfield"] = comparison_df["adaptive_reuse"] - comparison_df["greenfield"]

    print(df[["option", "total_cost", "carbon_tonnes", "carbon_cost"]])
    print()
    print(comparison_df)

    if save_outputs:
        df.to_csv(RESULTS_DIR / "deterministic_projects.csv", index=False)
        comparison_df.to_csv(RESULTS_DIR / "deterministic_comparison.csv", index=False)

    return comparison_df


if __name__ == "__main__":
    run_deterministic_analysis(save_outputs=True)
