# Phishing Detection: XGBoost Sample Classifier

A sample implementation demonstrating high-speed gradient boosting for website phishing detection, built as a proof-of-concept for our Final Year Project. This repository benchmarks both the full 30-feature UCI attribute space and a streamlined 15-criteria feature subset to evaluate predictive accuracy, feature importance, and real-time inference latency.

---

## Dataset Used
* **Phishing Websites Dataset (UCI ID 327)**: Corresponds to Dataset 1 in our literature review, comprising **11,055 binary webpage instances** parameterized over **30 structural URL address-bar, domain, and DOM metadata attributes**.
* **Train/Test Split**: 80% training (8,844 samples) / 20% testing (2,211 samples).

---

## Experimental Results vs. Literature Benchmarks

Both models utilize `XGBClassifier` configured with L1/L2 regularization (`alpha=0.1`, `reg_lambda=1.5`), learning rate shrinkage (`learning_rate=0.05`), sub-sampling (`subsample=0.8`, `colsample_bytree=0.8`), and histogram-based splitting (`tree_method='hist'`) to mitigate overfitting across high-dimensional web attributes.

| Metric | Full 30-Feature Run | 15-Feature Subset (18 Cols) | Literature Benchmark (30 Cols) |
| :--- | :---: | :---: | :---: |
| **Accuracy** | 97.11% | 94.48% | 98.32% |
| **Precision** | 96.41% | 94.15% | 98.72% |
| **Recall** | **98.57%** | 96.25% | 98.10% |
| **F1-Score** | 97.48% | 95.19% | 97.68% |
| **Training Duration** | 0.9401s | 2.6307s | 0.5060s |
| **Testing Latency (2,211 URLs)** | 0.0126s | 0.0345s | 0.0062s |

---

## Experiment 1: Full 30-Feature Baseline (`classifier.py`)

### Key Findings & Literature Validation
* **Peak Classification Yield**: Validates the literature's finding that XGBoost establishes superior predictive performance on tabular address-bar and metadata matrices, achieving **97.11% accuracy** and a **97.48% F1-score**.
* **Superior Threat Detection (Recall)**: Outperformed the literature's 98.10% recall benchmark by reaching **98.57%**, minimizing false negatives and ensuring fewer malicious phishing URLs bypass detection.
* **Sub-Second Operational Viability**: Recorded a total batch testing latency of **0.0126 seconds** across 2,211 test instances (~0.0057 ms per URL), confirming viability for real-time web traffic filtering.

---

## Experiment 2: Streamlined 15-Feature Subset (`classifier_15_features.py`)

To test real-world extraction efficiency without relying on slow third-party traffic/rank APIs (such as PageRank, Alexa traffic rank, or Google Index), the model was retrained using **15 core URL, SSL, and DOM criteria** (mapped to **18 columns** in the UCI dataset):

1. **URL Length** (`url_length`)
2. **IP Address in URL** (`having_ip_address`)
3. **URL Shortening** (`shortining_service`)
4. **HTTPS Protocol** (`https_token`)
5. **SSL Certificate** (`sslfinal_state`)
6. **Suspicious Keywords** (`abnormal_url` — structural proxy)
7. **Number of Subdomains** (`having_sub_domain`)
8. **Special Characters** (`having_at_symbol`, `prefix_suffix`, `double_slash_redirecting`)
9. **Domain Age** (`age_of_domain`)
10. **Domain Registration Length** (`domain_registration_length`)
11. **Favicon Analysis** (`favicon`)
12. **External Links** (`url_of_anchor`, `request_url`)
13. **Website Redirection** (`redirect`)
14. **Login Form Detection** (`sfh` — Server Form Handler proxy)
15. **DNS Record Analysis** (`dnsrecord`)

### Top 10 Contributing Features (Gain Importance)

| Rank | UCI Feature Column | Corresponding Criterion | Importance Score |
| :---: | :--- | :--- | :---: |
| 1 | `sslfinal_state` | SSL Certificate | **0.3474** |
| 2 | `url_of_anchor` | External Links (Anchors) | **0.3050** |
| 3 | `prefix_suffix` | Special Characters (`-` in domain) | **0.1426** |
| 4 | `shortining_service` | URL Shortening | 0.0257 |
| 5 | `sfh` | Login Form Detection (SFH) | 0.0240 |
| 6 | `having_sub_domain` | Number of Subdomains | 0.0178 |
| 7 | `double_slash_redirecting` | Special Characters (`//` redirect) | 0.0163 |
| 8 | `request_url` | External Links (Embedded Assets) | 0.0143 |
| 9 | `domain_registration_length` | Domain Registration Length | 0.0135 |
| 10 | `abnormal_url` | Suspicious Keywords / Abnormal URL | 0.0123 |

### Key Findings from Dimensionality Reduction
* **High Retention with 40% Fewer Features**: Reducing the input space from 30 columns to 18 resulted in only a **2.63% drop in accuracy** (97.11% $\rightarrow$ 94.48%) while sustaining a **96.25% recall rate**.
* **Dominance of Top 3 Signals**: Just three indicators—**SSL Certificate state (34.74%)**, **External Anchor Links (30.50%)**, and **Domain Hyphenation (14.26%)**—account for **79.5%** of the model's predictive decision weight.
* **Alignment with Feature Selection Literature**: Mirrors the literature review's synthesis on dimensionality compression (e.g., `InfoGainAttributeEval` compressing feature space by ~50% while preserving >94–96% accuracy), demonstrating that lightweight local feature extraction remains highly effective for live browser/API deployment.

---

## Project Structure & How to Run

```text
xgboost-classifier/
├── save_dataset.py             # Fetches UCI ID 327 and exports phishing_dataset.csv
├── phishing_dataset.csv        # 11,055 instances x 31 columns (30 features + target)
├── classifier.py               # Full 30-feature XGBoost training & evaluation script
├── classifier_15_features.py   # 15-criteria (18-column) subset evaluation & feature ranking
└── README.md                   # Experimental benchmarks and literature validation
```

### Setup & Execution
1. Install required dependencies:
   ```bash
   pip install xgboost scikit-learn pandas ucimlrepo
   ```
2. Fetch the dataset (if `phishing_dataset.csv` is not already present):
   ```bash
   python save_dataset.py
   ```
3. Run the full 30-feature baseline:
   ```bash
   python classifier.py
   ```
4. Run the 15-feature subset evaluation:
   ```bash
   python classifier_15_features.py
   ```

---

## Literature References
1. **R. Alazaidah et al.**, *"Website Phishing Detection Using Machine Learning Techniques,"* J. Stat. Appl. Proba., vol. 13, no. 1, pp. 119–129, 2024.
2. **V. Shahrivari, M. M. Darabi, and M. Izadi**, *"Phishing Detection Using Machine Learning Techniques,"* arXiv preprint arXiv:2009.11116, 2020.
3. **T. Chen and C. Guestrin**, *"XGBoost: A Scalable Tree Boosting System,"* in Proc. 22nd ACM SIGKDD Int. Conf. Knowl. Discovery Data Mining, 2016, pp. 785–794.