import pandas as pd

from .config import BASELINE_INPUTS, CARBON_PRICE_BASE, RESULTS_DIR, SENSITIVITY_RANGES
from .models import GreenfieldProject, AdaptiveReuseProject
from .plotting import save_line_plot


def evaluate_difference(
    carbon_price: float,
    salvage_value: float,
    disassembly_cost: float,
    reuse_labor_cost: float,
) -> float:
    gc = GreenfieldProject(**BASELINE_INPUTS["greenfield"])
    ar_inputs = dict(BASELINE_INPUTS["adaptive_reuse"])
    ar_inputs["salvage_value"] = salvage_value
    ar_inputs["disassembly_cost"] = disassembly_cost
    ar_inputs["labor_cost"] = reuse_labor_cost
    ar = AdaptiveReuseProject(**ar_inputs)
    return ar.total_cost(carbon_price) - gc.total_cost(carbon_price)


def run_sensitivity_analysis(save_outputs: bool = True) -> dict[str, pd.DataFrame]:
    outputs = {}

    carbon_rows = []
    for carbon_price in SENSITIVITY_RANGES["carbon_price"]:
        diff = evaluate_difference(
            carbon_price=carbon_price,
            salvage_value=BASELINE_INPUTS["adaptive_reuse"]["salvage_value"],
            disassembly_cost=BASELINE_INPUTS["adaptive_reuse"]["disassembly_cost"],
            reuse_labor_cost=BASELINE_INPUTS["adaptive_reuse"]["labor_cost"],
        )
        carbon_rows.append({"carbon_price": carbon_price, "cost_diff_ar_minus_gc": diff})
    carbon_df = pd.DataFrame(carbon_rows)
    outputs["carbon_price"] = carbon_df

    salvage_rows = []
    for salvage_value in SENSITIVITY_RANGES["salvage_value"]:
        diff = evaluate_difference(
            carbon_price=CARBON_PRICE_BASE,
            salvage_value=salvage_value,
            disassembly_cost=BASELINE_INPUTS["adaptive_reuse"]["disassembly_cost"],
            reuse_labor_cost=BASELINE_INPUTS["adaptive_reuse"]["labor_cost"],
        )
        salvage_rows.append({"salvage_value": salvage_value, "cost_diff_ar_minus_gc": diff})
    salvage_df = pd.DataFrame(salvage_rows)
    outputs["salvage_value"] = salvage_df

    disassembly_rows = []
    for disassembly_cost in SENSITIVITY_RANGES["disassembly_cost"]:
        diff = evaluate_difference(
            carbon_price=CARBON_PRICE_BASE,
            salvage_value=BASELINE_INPUTS["adaptive_reuse"]["salvage_value"],
            disassembly_cost=disassembly_cost,
            reuse_labor_cost=BASELINE_INPUTS["adaptive_reuse"]["labor_cost"],
        )
        disassembly_rows.append({"disassembly_cost": disassembly_cost, "cost_diff_ar_minus_gc": diff})
    disassembly_df = pd.DataFrame(disassembly_rows)
    outputs["disassembly_cost"] = disassembly_df

    labor_rows = []
    for labor_cost in SENSITIVITY_RANGES["reuse_labor_cost"]:
        diff = evaluate_difference(
            carbon_price=CARBON_PRICE_BASE,
            salvage_value=BASELINE_INPUTS["adaptive_reuse"]["salvage_value"],
            disassembly_cost=BASELINE_INPUTS["adaptive_reuse"]["disassembly_cost"],
            reuse_labor_cost=labor_cost,
        )
        labor_rows.append({"reuse_labor_cost": labor_cost, "cost_diff_ar_minus_gc": diff})
    labor_df = pd.DataFrame(labor_rows)
    outputs["reuse_labor_cost"] = labor_df

    if save_outputs:
        carbon_df.to_csv(RESULTS_DIR / "sensitivity_carbon_price.csv", index=False)
        salvage_df.to_csv(RESULTS_DIR / "sensitivity_salvage_value.csv", index=False)
        disassembly_df.to_csv(RESULTS_DIR / "sensitivity_disassembly_cost.csv", index=False)
        labor_df.to_csv(RESULTS_DIR / "sensitivity_reuse_labor_cost.csv", index=False)

        save_line_plot(
            carbon_df["carbon_price"],
            carbon_df["cost_diff_ar_minus_gc"],
            title="Sensitivity to Carbon Price",
            xlabel="Carbon Price",
            ylabel="Cost Difference (AR - GC)",
            output_path=RESULTS_DIR / "sensitivity_carbon_price.png",
        )
        save_line_plot(
            salvage_df["salvage_value"],
            salvage_df["cost_diff_ar_minus_gc"],
            title="Sensitivity to Salvage Value",
            xlabel="Salvage Value",
            ylabel="Cost Difference (AR - GC)",
            output_path=RESULTS_DIR / "sensitivity_salvage_value.png",
        )
        save_line_plot(
            disassembly_df["disassembly_cost"],
            disassembly_df["cost_diff_ar_minus_gc"],
            title="Sensitivity to Disassembly Cost",
            xlabel="Disassembly Cost",
            ylabel="Cost Difference (AR - GC)",
            output_path=RESULTS_DIR / "sensitivity_disassembly_cost.png",
        )
        save_line_plot(
            labor_df["reuse_labor_cost"],
            labor_df["cost_diff_ar_minus_gc"],
            title="Sensitivity to Adaptive Reuse Labor Cost",
            xlabel="Adaptive Reuse Labor Cost",
            ylabel="Cost Difference (AR - GC)",
            output_path=RESULTS_DIR / "sensitivity_reuse_labor_cost.png",
        )

    for name, df in outputs.items():
        print(f"\n{name}")
        print(df.head())

    return outputs


if __name__ == "__main__":
    run_sensitivity_analysis(save_outputs=True)
