# ── STEP 1: Import Libraries ──
import pandas as pd  # Read dataset and compute group averages
import matplotlib.pyplot as plt  # Plot comparison bar chart

# ── STEP 2: Load Local Dataset ──
df = pd.read_csv("phishing_urls.csv")  # Load saved dataset from Step 1
numeric_cols = [col for col in df.columns if col not in ["Domain", "Label"]]

# ── STEP 3: Compare Mean Feature Rates (Legitimate vs Phishing) ──
comparison = df.groupby("Label")[numeric_cols].mean().T  # Transpose for easy reading
comparison.columns = ["Legitimate_0", "Phishing_1"]
comparison["Difference"] = (comparison["Phishing_1"] - comparison["Legitimate_0"]).abs()
comparison = comparison.sort_values(by="Difference", ascending=False).round(3)

print("=== TOP DISTINGUISHING PHISHING FEATURES ===")
print(comparison)

# ── STEP 4: Visualize Top 8 Distinguishing Features ──
top8 = comparison.head(8)[["Legitimate_0", "Phishing_1"]]
ax = top8.plot(kind="bar", figsize=(10, 5), color=["#2b8cbe", "#e34a33"])
plt.title("Legitimate (0) vs Phishing (1) Feature Rates")
plt.ylabel("Mean Rate (0 to 1)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("step2_phishing_features.png", dpi=150)  # Save chart to project folder
print("\nSaved chart successfully: step2_phishing_features.png")