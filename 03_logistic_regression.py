# ── STEP 1: Import Libraries ──
import numpy as np  # Compute Odds Ratios using exponential function
import pandas as pd  # Read dataset and organize feature weights
from sklearn.model_selection import train_test_split  # Split train and test sets
from sklearn.linear_model import LogisticRegression  # Binary classification model

# ── STEP 2: Load Data & Select Informative Features ──
df = pd.read_csv("phishing_urls.csv")  # Load saved dataset from Step 1
X = df.drop(columns=["Domain", "Label", "https_Domain"])  # Drop text, target, and zero-variance column
y = df["Label"]  # Target label (0 = Legitimate, 1 = Phishing)

# ── STEP 3: Split into 80% Training & 20% Testing Sets ──
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# ── STEP 4: Train Binary Logistic Regression Model ──
model = LogisticRegression(max_iter=1000)  # Fit logistic model
model.fit(X_train, y_train)  # Learn patterns from 8,000 training URLs

# ── STEP 5: Inspect Feature Weights & Odds Ratios ──
weights = pd.DataFrame({
    "Feature": X.columns,
    "Coefficient": model.coef_[0].round(3),
    "Odds_Ratio": np.exp(model.coef_[0]).round(3)
}).sort_values(by="Odds_Ratio", ascending=False)

print(f"Training Samples: {len(X_train)} | Testing Samples: {len(X_test)}")
print("\n=== LOGISTIC REGRESSION FEATURE IMPACT (ODDS RATIOS) ===")
print(weights.to_string(index=False))