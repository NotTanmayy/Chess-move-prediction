import csv
from pathlib import Path
import matplotlib.pyplot as plt

Project_dir = Path(__file__).resolve().parent.parent
Results_folder = Project_dir / "results"
Results_folder.mkdir(parents=True, exist_ok=True)

Results = [
    {
        "Model": "Bigram",
        "Top_1_Overall": 7.63,
        "Top_3_Overall": 15.66,
        "Top_5_Overall": 20.19,
        "Top_1_Covered": 7.63,
        "Top_3_Covered": 15.66,
        "Top_5_Covered": 20.19,
        "Coverage": 100.00
    },
    {
        "Model": "Trigram",
        "Top_1_Overall": 9.42,
        "Top_3_Overall": 16.20,
        "Top_5_Overall": 19.38,
        "Top_1_Covered": 13.95,
        "Top_3_Covered": 23.99,
        "Top_5_Covered": 28.71,
        "Coverage": 67.52
    }
]

CSV_file = Results_folder / "model_comparison.csv"
with open(CSV_file, "w", newline="", encoding="utf-8") as File:
    Columns = Results[0].keys()
    Writer = csv.DictWriter(File, fieldnames=Columns)
    Writer.writeheader()
    Writer.writerows(Results)
print("Results CSV saved:", CSV_file)

# Preping values for charts
Models = [Row["Model"] for Row in Results]

Top_1 = [Row["Top_1_Overall"] for Row in Results]
Top_3 = [Row["Top_3_Overall"] for Row in Results]
Top_5 = [Row["Top_5_Overall"] for Row in Results]

Coverage = [Row["Coverage"] for Row in Results]

# Chart 1: Accuracy comparison
Positions = range(len(Models))
Bar_width = 0.25

plt.figure(figsize=(9, 5))
plt.bar([Position - Bar_width for Position in Positions], Top_1, width=Bar_width, label="Top-1")
plt.bar(Positions, Top_3, width=Bar_width, label="Top-3")
plt.bar([Position + Bar_width for Position in Positions], Top_5, width=Bar_width, label="Top-5")

plt.xticks(list(Positions), Models)
plt.ylabel("Accuracy (%)")
plt.xlabel("Statistical Models")
plt.title("Bigram vs Trigram: Prediction Accuracy")
plt.legend()
plt.tight_layout()

Accuracy_chart = Results_folder / "accuracy_comparison.png"
plt.savefig(Accuracy_chart, dpi=300)
plt.close()

print("Accuracy chart saved:", Accuracy_chart)

# Chart 2: Coverage comparison
plt.figure(figsize=(8, 5))
plt.bar(Models, Coverage)
plt.ylabel("Coverage (%)")
plt.xlabel("Statistical Models")
plt.title("Bigram vs Trigram: Model Coverage")
plt.ylim(0, 110)
plt.tight_layout()

Coverage_chart = Results_folder / "coverage_comparison.png"
plt.savefig(Coverage_chart, dpi=300)
plt.close()

print("Coverage chart saved:", Coverage_chart)
print("\nAll result files generated successfully!")
