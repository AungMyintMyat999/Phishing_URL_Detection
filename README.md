# Phishing URL Detection

A machine learning classification project that detects phishing websites (`1`) versus legitimate websites (`0`) using 10,000 URLs and 15 structural/domain indicators. Built with Python (`pandas`, `scikit-learn`, `matplotlib`) to combine statistical interpretability (Odds Ratios) with predictive model benchmarking.

## Project Highlights
* **Dataset:** 10,000 balanced URLs (5,000 legitimate, 5,000 phishing) with zero missing values.
* **Top Risk Signals:** Domains using hyphens (`Prefix/Suffix`) increase phishing odds by **36.8x**, `@` symbols by **15.3x**, and raw IP addresses by **14.3x**.
* **Model Upgrade:** Upgraded from a Logistic Regression baseline (`79.75%` Accuracy, `64.6%` Recall) to a **Random Forest** classifier, boosting test performance to **86.70% Accuracy**, **79.90% Phishing Recall**, and **0.9254 ROC-AUC**.

---

## Project Structure
* `01_data_loading_and_audit.py` — Downloads the dataset, checks shape and missing values, and saves `phishing_urls.csv`.
* `02_feature_exploration.py` — Compares feature rates between classes, flags zero-variance columns (`https_Domain`), and exports `step2_phishing_features.png`.
* `03_logistic_regression.py` — Splits data (80% train / 20% test), trains a Binary Logistic Regression model, and computes Odds Ratios.
* `04_model_evaluation.py` — Evaluates test accuracy, precision, recall, and ROC-AUC, and exports `step4_confusion_matrix.png`.
* `05_model_comparison.py` — Benchmarks Logistic Regression against Random Forest (100 trees) on 2,000 unseen test URLs and exports `step5_model_comparison.png`.

---

## Key Findings

### 1. Top Phishing Indicators (Logistic Regression Odds Ratios)
| Feature | Coefficient (`B`) | Odds Ratio | What It Means |
| :--- | :---: | :---: | :--- |
| **`Prefix/Suffix`** | `+3.606` | **36.82x** | Hyphens (`-`) in domain names strongly signal fake sites |
| **`Have_At`** | `+2.726` | **15.27x** | Embedding `@` in URLs redirects users to malicious hosts |
| **`Have_IP`** | `+2.659` | **14.28x** | Using raw IP addresses instead of domain names |
| **`iFrame`** | `+1.523` | **4.59x** | Hidden HTML frames used to mask malicious pages |
| **`Web_Traffic`** | `-0.542` | **0.58x** | High web traffic lowers phishing odds by ~42% |

![Top Phishing Features](step2_phishing_features.png)

### 2. Model Performance Comparison (2,000 Unseen Test URLs)
| Model | Accuracy | Phishing Precision | Phishing Recall | F1-Score | ROC-AUC | Key Takeaway |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Logistic Regression** | `79.75%` | `92.68%` | `64.60%` | `76.13%` | `0.8742` | High alert precision, but misses 35.4% of attacks |
| **Random Forest** | **`86.70%`** | **`92.48%`** | **`79.90%`** | **`85.73%`** | **`0.9254`** | Captures +15.3% more attacks without raising false alarms |

![Confusion Matrix](step4_confusion_matrix.png)
![Model Comparison](step5_model_comparison.png)

---

## How to Run
```bash
git clone [https://github.com/AungMyintMyat999/Phishing_URL_Detection.git](https://github.com/AungMyintMyat999/Phishing_URL_Detection.git)
cd Phishing_URL_Detection
pip install pandas numpy matplotlib scikit-learn

python 01_data_loading_and_audit.py
python 02_feature_exploration.py
python 03_logistic_regression.py
python 04_model_evaluation.py
python 05_model_comparison.py
