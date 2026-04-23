from pathlib import Path
import matplotlib.pyplot as plt


def save_histogram(data, title: str, xlabel: str, output_path: Path, bins: int = 40) -> None:
    plt.figure(figsize=(8, 5))
    plt.hist(data, bins=bins)
    plt.axvline(0, linestyle="--")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()


def save_scatter(x, y, title: str, xlabel: str, ylabel: str, output_path: Path) -> None:
    plt.figure(figsize=(8, 5))
    plt.scatter(x, y, alpha=0.3, s=10)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()


def save_line_plot(x, y, title: str, xlabel: str, ylabel: str, output_path: Path) -> None:
    plt.figure(figsize=(8, 5))
    plt.plot(x, y, marker="o")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()
