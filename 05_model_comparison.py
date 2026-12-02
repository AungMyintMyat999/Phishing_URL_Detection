# ── STEP 1: Import Libraries ──
import pandas as pd  # Organize comparison metrics table
import matplotlib.pyplot as plt  # Plot side-by-side model comparison
from sklearn.model_selection import train_test_split  # Keep identical 80/20 split
from sklearn.linear_model import LogisticRegression  # Baseline linear classifier
from sklearn.ensemble import RandomForestClassifier  # Tree-based ensemble classifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

# ── STEP 2: Load Dataset & Split Train/Test Sets ──
df = pd.read_csv("phishing_urls.csv")  # Load saved dataset
X = df.drop(columns=["Domain", "Label", "https_Domain"])  # Informative features
y = df["Label"]  # Target label (0 = Legitimate, 1 = Phishing)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# ── STEP 3: Train & Evaluate Both Models ──
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42)
}

results = []
for name, clf in models.items():
    clf.fit(X_train, y_train)  # Train model on 8,000 URLs
    y_pred = clf.predict(X_test)  # Predict class on 2,000 unseen URLs
    y_prob = clf.predict_proba(X_test)[:, 1]  # Predict phishing probability

    results.append({
        "Model": name,
        "Accuracy": round(accuracy_score(y_test, y_pred) * 100, 2),
        "Phishing_Precision": round(precision_score(y_test, y_pred) * 100, 2),
        "Phishing_Recall": round(recall_score(y_test, y_pred) * 100, 2),
        "F1_Score": round(f1_score(y_test, y_pred) * 100, 2),
        "ROC_AUC": round(roc_auc_score(y_test, y_prob), 4)
    })

# ── STEP 4: Print & Plot Comparison ──
comparison_df = pd.DataFrame(results)
print("=== MODEL PERFORMANCE COMPARISON (2,000 UNSEEN TEST URLs) ===")
print(comparison_df.to_string(index=False))

plot_df = comparison_df.set_index("Model")[["Accuracy", "Phishing_Precision", "Phishing_Recall", "F1_Score"]]
ax = plot_df.T.plot(kind="bar", figsize=(9, 5), color=["#2b8cbe", "#2ca25f"])
plt.title("Logistic Regression vs. Random Forest (Test Set %)")
plt.ylabel("Score (%)")
plt.ylim(0, 105)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("step5_model_comparison.png", dpi=150)  # Export chart
print("\nSaved chart successfully: step5_model_comparison.png")