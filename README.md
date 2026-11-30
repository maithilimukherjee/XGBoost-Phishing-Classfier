# Phishing Detection: XGBoost Classifier

A Python implementation of an XGBoost classifier for detecting phishing websites using the UCI Phishing Websites dataset. The classifier evaluates URL, domain, SSL, redirection, form-handler, DNS, and external-link indicators.

## Dataset

The project uses the **Phishing Websites Dataset (UCI ID 327)** through `phishing_dataset.csv`.

- 11,055 samples
- 30 available input features
- Target column: `result`
- `-1` indicates phishing; `1` indicates legitimate
- Labels are normalized by the classifier so phishing is `0` and legitimate is `1`

## Model Features

The latest implementation in `classifier.py` uses an explicit subset mapped to 15 detection criteria (18 selected dataset columns where sub-criteria are needed). It also supports the `domain_registeration_length` spelling used by some UCI dataset mirrors.

| Criterion | Dataset columns |
|---|---|
| URL length | `url_length` |
| IP address in URL | `having_ip_address` |
| URL shortening | `shortining_service` |
| HTTPS token | `https_token` |
| SSL certificate state | `sslfinal_state` |
| Suspicious URL structure | `abnormal_url` |
| Subdomain structure | `having_sub_domain` |
| Special characters | `having_at_symbol`, `prefix_suffix`, `double_slash_redirecting` |
| Domain age | `age_of_domain` |
| Domain registration length | `domain_registration_length` or `domain_registeration_length` |
| Favicon analysis | `favicon` |
| External links | `url_of_anchor`, `request_url` |
| Website redirection | `redirect` |
| Login form detection | `sfh` |
| DNS record analysis | `dnsrecord` |

## Model Configuration

`classifier.py` trains a binary XGBoost classifier with:

- 80/20 train-test split with `random_state=42`
- 300 estimators
- Learning rate: `0.05`
- Maximum tree depth: `8`
- L1 regularization: `0.1`
- L2 regularization: `1.5`
- Row subsampling: `0.8`
- Column subsampling: `0.8`
- Histogram tree method
- Logistic binary objective

After training, the script prints accuracy, precision, recall, F1-score, training duration, testing latency, and the top 10 feature importances.

## Evaluation

| Metric | Local Run | Literature Benchmark |
|---|---:|---:|
| Accuracy | 97.11% | 98.32% |
| Precision | 96.41% | 98.72% |
| Recall | 98.57% | 98.10% |
| F1-Score | 97.48% | 97.68% |
| Testing Latency | 0.0126s | 0.0062s |
| Training Duration | 0.9401s | 0.5060s |

The literature benchmarks are reference comparisons; timings and results depend on the local environment and dataset mirror.

## Run Locally

Install the Python dependencies and run the classifier:

```bash
pip install ucimlrepo pandas xgboost scikit-learn
python save_dataset.py
python classifier.py
```

`save_dataset.py` downloads UCI dataset 327 and writes `phishing_dataset.csv`. It is only needed if the CSV is missing or needs refreshing.
