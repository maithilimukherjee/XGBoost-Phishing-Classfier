# Phishing Detection: XGBoost Sample Classifier

A Python implementation of an XGBoost classifier for detecting phishing activity. This proof-of-concept uses the UCI Phishing Websites dataset to evaluate website-level and URL-level phishing indicators.

## Dataset

The model uses the **Phishing Websites Dataset (UCI ID 327)**, containing 11,055 binary samples with 30 input features. The target column is `result`, where `-1` indicates phishing and `1` indicates legitimate.

## Classifier Features

| # | Feature | Description |
|---:|---|---|
| 1 | `having_ip_address` | URL uses an IP address instead of a domain name |
| 2 | `url_length` | Length category of the URL |
| 3 | `shortining_service` | URL uses a URL shortening service |
| 4 | `having_at_symbol` | URL contains an `@` symbol |
| 5 | `double_slash_redirecting` | `//` appears in the URL path for redirection |
| 6 | `prefix_suffix` | Dash separates the domain prefix and suffix |
| 7 | `having_sub_domain` | Subdomain structure and count |
| 8 | `sslfinal_state` | Trustworthiness of the SSL certificate and domain age |
| 9 | `domain_registration_length` | Domain registration period |
| 10 | `favicon` | Favicon loaded from a domain other than the page domain |
| 11 | `port` | URL uses a nonstandard port |
| 12 | `https_token` | `https` appears in a misleading part of the URL |
| 13 | `request_url` | External objects requested by the page |
| 14 | `url_of_anchor` | Anchor tags whose targets differ from the page domain |
| 15 | `links_in_tags` | Links found in meta, script, and link HTML tags |
| 16 | `sfh` | Server form handler behavior |
| 17 | `submitting_to_email` | Form data submitted to an email address |
| 18 | `abnormal_url` | URL identity differs from the website WHOIS identity |
| 19 | `redirect` | Number of redirects |
| 20 | `on_mouseover` | Suspicious status-bar changes on mouse hover |
| 21 | `rightclick` | Right-click functionality is disabled |
| 22 | `popupwindow` | Page requests information through popup windows |
| 23 | `iframe` | Page uses an iframe without a visible border |
| 24 | `age_of_domain` | Domain age |
| 25 | `dnsrecord` | Domain has an active DNS record |
| 26 | `web_traffic` | Relative website traffic rank |
| 27 | `page_rank` | Google PageRank |
| 28 | `google_index` | Website is indexed by Google |
| 29 | `links_pointing_to_page` | Number of external links pointing to the page |
| 30 | `statistical_report` | Host appears in statistical phishing reports |

## Evaluation

| Metric | Local Run | Literature Benchmark |
|---|---:|---:|
| Accuracy | 97.11% | 98.32% |
| Precision | 96.41% | 98.72% |
| Recall | 98.57% | 98.10% |
| F1-Score | 97.48% | 97.68% |
| Testing Latency | 0.0126s | 0.0062s |
| Training Duration | 0.9401s | 0.5060s |

## Run Locally

```bash
pip install xgboost scikit-learn pandas
python classifier.py
```
