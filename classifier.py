import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import time

# 1. Load dataset and normalize column names to lowercase
df = pd.read_csv('phishing_dataset.csv')
df.columns = df.columns.str.strip().str.lower()

# Handle minor spelling variation across UCI mirrors
reg_col = (
    'domain_registration_length'
    if 'domain_registration_length' in df.columns
    else 'domain_registeration_length'
)

# 2. Select columns corresponding to your 15 features
selected_features = [
    'url_length',                 # 1. URL Length
    'having_ip_address',          # 2. IP Address in URL
    'shortining_service',         # 3. URL Shortening
    'https_token',                # 4. HTTPS Protocol
    'sslfinal_state',             # 5. SSL Certificate
    'abnormal_url',               # 6. Suspicious Keywords (structural proxy)
    'having_sub_domain',          # 7. Number of Subdomains
    'having_at_symbol',           # 8a. Special Characters ('@')
    'prefix_suffix',              # 8b. Special Characters ('-')
    'double_slash_redirecting',   # 8c. Special Characters ('//')
    'age_of_domain',              # 9. Domain Age
    reg_col,                      # 10. Domain Registration Length
    'favicon',                    # 11. Favicon Analysis
    'url_of_anchor',              # 12a. External Links (anchors)
    'request_url',                # 12b. External Links (embedded assets)
    'redirect',                   # 13. Website Redirection
    'sfh',                        # 14. Login Form Detection (Server Form Handler)
    'dnsrecord'                   # 15. DNS Record Analysis
]

X = df[selected_features]
target_col = df.columns[-1]
y = df[target_col].replace(-1, 0)

# 3. Train-Test Split (80/20, identical split for fair comparison)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Initialize Tuned XGBoost Classifier
clf = xgb.XGBClassifier(
    objective='binary:logistic',
    learning_rate=0.05,
    n_estimators=300,
    max_depth=8,
    alpha=0.1,
    reg_lambda=1.5,
    subsample=0.8,
    colsample_bytree=0.8,
    tree_method='hist',
    eval_metric='logloss',
    random_state=42
)

# 5. Train & Measure Training Duration
start_train = time.time()
clf.fit(X_train, y_train)
train_time = time.time() - start_train

# 6. Predict & Measure Testing Latency
start_test = time.time()
y_pred = clf.predict(X_test)
test_time = time.time() - start_test

# 7. Evaluate Efficacy
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("--- XGBoost Results (15-Feature Subset) ---")
print(f"Columns Used: {len(selected_features)} (mapped from your 15 criteria)")
print(f"Accuracy:     {accuracy * 100:.2f}%")
print(f"Precision:    {precision * 100:.2f}%")
print(f"Recall:       {recall * 100:.2f}%")
print(f"F1-Score:     {f1 * 100:.2f}%")
print("-" * 43)
print(f"Training Duration: {train_time:.4f} seconds")
print(f"Testing Latency:   {test_time:.4f} seconds")

# 8. Rank Top Contributing Features
importances = pd.Series(
    clf.feature_importances_, index=selected_features
).sort_values(ascending=False)

print("\n--- Top 10 Feature Importances ---")
for feat, score in importances.head(10).items():
    print(f"{feat:<28}: {score:.4f}")