# Phishing URL Detection

A machine learning classification project that detects phishing websites (`1`) versus legitimate websites (`0`) using 10,000 URLs and 15 structural/domain indicators. Built with Python (`pandas`, `scikit-learn`, `matplotlib`) to combine statistical interpretability (Odds Ratios) with predictive evaluation.

## Project Highlights
* **Dataset:** 10,000 balanced URLs (5,000 legitimate, 5,000 phishing) with zero missing values.
* **Top Risk Signals:** Domains using hyphens (`Prefix/Suffix`) increase phishing odds by **36.8x**, `@` symbols by **15.3x**, and raw IP addresses by **14.3x**.
* **Test Performance:** Achieved **79.75% Accuracy**, **0.8742 ROC-AUC**, and **93% Phishing Precision** on 2,000 unseen test URLs.

---

## Project Structure
* `01_data_loading_and_audit.py` — Downloads the dataset, checks shape and missing values, and saves `phishing_urls.csv`.
* `02_feature_exploration.py` — Compares feature rates between classes, flags zero-variance columns (`https_Domain`), and exports `step2_phishing_features.png`.
* `03_logistic_regression.py` — Splits data (80% train / 20% test), trains a Binary Logistic Regression model, and computes Odds Ratios.
* `04_model_evaluation.py` — Evaluates test accuracy, precision, recall, and ROC-AUC, and exports `step4_confusion_matrix.png`.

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

### 2. Model Evaluation (2,000 Unseen Test URLs)
| Class | Precision | Recall | F1-Score | Support | Key Takeaway |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Legitimate (`0`)** | 0.73 | 0.95 | 0.82 | 1,000 | 949 safe URLs correctly allowed (only 51 false alarms) |
| **Phishing (`1`)** | 0.93 | 0.65 | 0.76 | 1,000 | 93% alert accuracy; catches 646 attacks (354 evaded) |
| **Weighted Avg** | **0.83** | **0.80** | **0.79** | **2,000** | Strong baseline (`Accuracy = 79.75%`, `ROC-AUC = 0.8742`) |

![Confusion Matrix](step4_confusion_matrix.png)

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
