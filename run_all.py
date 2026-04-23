from src.deterministic_model import run_deterministic_analysis
from src.monte_carlo_simulation import run_monte_carlo_analysis
from src.sensitivity_analysis import run_sensitivity_analysis
from src.disassembly_optimization import run_disassembly_demo


if __name__ == "__main__":
    print("=" * 80)
    print("Running deterministic comparison")
    print("=" * 80)
    run_deterministic_analysis(save_outputs=True)

    print("\n" + "=" * 80)
    print("Running Monte Carlo simulation")
    print("=" * 80)
    run_monte_carlo_analysis(save_outputs=True)

    print("\n" + "=" * 80)
    print("Running sensitivity analysis")
    print("=" * 80)
    run_sensitivity_analysis(save_outputs=True)

    print("\n" + "=" * 80)
    print("Running selective disassembly optimization demo")
    print("=" * 80)
    run_disassembly_demo(save_outputs=True)

    print("\nAll analyses completed. Check the results/ folder.")
