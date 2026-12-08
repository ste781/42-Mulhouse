from typing import Any
from importlib.metadata import version, PackageNotFoundError


def check_dependencies(packages: list[str]) -> bool:
    all_good = True
    for pkg in packages:
        try:
            if pkg == "pandas":
                suppl = "- Data manipulation ready"
            if pkg == "numpy":
                suppl = "- Numerical computation ready"
            if pkg == "request":
                suppl = "- Network access ready"
            if pkg == "matplotlib":
                suppl = "- Visualization ready"
            print("[OK]", f"({version(pkg)})", pkg, suppl)
        except PackageNotFoundError:
            print("[MISSING]", pkg)
            all_good = False
    return all_good

def generate_matrix_data() -> Any:
    import numpy as np

    n = 1000
    data = np.random.normal(loc=0, scale=1, size=(n, 2))
    return data

def analyze_data(data: Any) -> Any:
    import pandas as pd

    pandas_data = pd.DataFrame(data)
    shape_data = pandas_data.shape
    median_data = pandas_data.median()
    mean_data = pandas_data.mean()
    return shape_data, median_data, mean_data

def visualize(data: Any) -> None:
    import matplotlib.pyplot as plt

    plt.scatter(data[:, 0], data[:, 1])
    plt.xlabel("X pos")
    plt.ylabel("Y pos")
    plt.title("point sur un graphique")
    plt.savefig("matrix_analysis.png")
    return

def run_matrix_analysis() -> None:
    try:
        data = generate_matrix_data()
        print("\nAnalyzing Matrix data...")
        print("Processing 1000 data points...")
        analyze_data(data)
        print("Generating visualization...")
        visualize(data)
        print("\nAnalysis complete!")
        print("Results saved to: matrix_analysis.png")
    except ImportError as e:
        print(f"CRITICAL: Failed to load analysis modules: {e}")

def main() -> None:
    required = ["pandas", "numpy", "requests", "matplotlib"]
    if check_dependencies(required):
        run_matrix_analysis()
    else:
        print("\nPour run avec pip:")
        print(
            "python3 -m venv nom_du_venv\n"
            "source nom_du_venv/bin/activate\n"
            "pip install -r requirements.txt\n"
            "python loading.py\n"
            "deactivate"
        )
        print("\nPour run avec poetry:")
        print(
            "poetry install\n"
            "poetry run python loading.py\n"
        )

if __name__ == "__main__":
    main()
