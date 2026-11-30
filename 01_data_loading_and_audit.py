# ── STEP 1: Import Library ──
import pandas as pd  # Handle tabular dataset and auditing

# ── STEP 2: Load & Save Phishing URL Dataset ──
url = "https://raw.githubusercontent.com/shreyagopal/Phishing-Website-Detection-by-Machine-Learning-Techniques/master/DataFiles/5.urldata.csv"
df = pd.read_csv(url)  # Fetch dataset from URL
df.to_csv("phishing_urls.csv", index=False)  # Save local copy for offline steps

# ── STEP 3: Dataset Shape & Columns Audit ──
print("=== DATASET OVERVIEW ===")
print(f"Total Rows (URLs): {df.shape[0]}")
print(f"Total Columns (Features): {df.shape[1]}")
print("\n=== COLUMN NAMES ===")
print(list(df.columns))

# ── STEP 4: Missing Values & Target Class Balance Check ──
print("\n=== MISSING VALUES ===")
print(f"Total Missing Cells: {df.isnull().sum().sum()}")

print("\n=== TARGET LABEL DISTRIBUTION (0 = Legitimate, 1 = Phishing) ===")
print(df["Label"].value_counts())