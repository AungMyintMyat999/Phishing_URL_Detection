# ── STEP 1: Import Libraries ──
import pandas as pd  # Read local dataset
import matplotlib.pyplot as plt  # Export confusion matrix chart
from sklearn.model_selection import train_test_split  # Keep identical 80/20 split
from sklearn.linear_model import LogisticRegression  # Binary classifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    roc_auc_score,
)

# ── STEP 2: Load Data & Reproduce Train/Test Split ──
df = pd.read_csv("phishing_urls.csv")  # Load saved dataset from Step 1
X = df.drop(columns=["Domain", "Label", "https_Domain"])
y = df["Label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# ── STEP 3: Train Model & Predict on Unseen Test URLs ──
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)  # Predicted class (0 or 1)
y_prob = model.predict_proba(X_test)[:, 1]  # Probability of being Phishing (1)

# ── STEP 4: Print Evaluation Metrics ──
acc = accuracy_score(y_test, y_pred)
auc = roc_auc_score(y_test, y_prob)

print("=== MODEL EVALUATION ON 2,000 UNSEEN TEST URLs ===")
print(f"Overall Accuracy : {acc * 100:.2f}%")
print(f"ROC-AUC Score    : {auc:.4f}")
print("\n=== DETAILED CLASSIFICATION REPORT ===")
print(classification_report(y_test, y_pred, target_names=["Legitimate (0)", "Phishing (1)"]))

# ── STEP 5: Save Confusion Matrix Visualization ──
cm = confusion_matrix(y_test, y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=["Legitimate (0)", "Phishing (1)"])
disp.plot(cmap="Blues", values_format="d")
plt.title("Confusion Matrix - Logistic Regression (Test Set)")
plt.tight_layout()
plt.savefig("step4_confusion_matrix.png", dpi=150)  # Save chart to project folder
print("Saved chart successfully: step4_confusion_matrix.png")