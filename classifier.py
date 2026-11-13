import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import time

# 1. Load the dataset
df = pd.read_csv('phishing_dataset.csv')

# The target column in the UCI dataset is usually the last one, named 'class' or 'Result'
target_col = df.columns[-1]
X = df.drop(columns=[target_col])
y = df[target_col]

# XGBoost requires labels to be 0 and 1. 
# The UCI dataset often uses -1 for phishing and 1 for legitimate.
y = y.replace(-1, 0)

# 2. Train-Test Split (80/20)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Initialize XGBoost Classifier 
# 3. Initialize XGBoost Classifier (Tuned to paper specs)
clf = xgb.XGBClassifier(
    objective='binary:logistic',
    learning_rate=0.05,       # Learning rate shrinkage
    n_estimators=300,         # More trees to compensate for the lower learning rate
    max_depth=8,              # Slightly deeper trees to capture complex URL/DOM patterns
    alpha=0.1,                # L1 regularization 
    reg_lambda=1.5,           # L2 regularization 
    subsample=0.8,            # Data sub-sampling to prevent overfitting
    colsample_bytree=0.8,     # Attribute sub-sampling 
    tree_method='hist',       # Implements weighted quantile sketch principles for high speed
    eval_metric='logloss'
)

# 4. Train the Model & Measure Training Latency
start_train = time.time()
clf.fit(X_train, y_train)
train_time = time.time() - start_train

# 5. Predict & Measure Testing Latency
start_test = time.time()
y_pred = clf.predict(X_test)
test_time = time.time() - start_test

# 6. Evaluate Efficacy
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("--- XGBoost Classification Results ---")
print(f"Accuracy:  {accuracy * 100:.2f}%")
print(f"Precision: {precision * 100:.2f}%")
print(f"Recall:    {recall * 100:.2f}%")
print(f"F1-Score:  {f1 * 100:.2f}%")
print("-" * 36)
print(f"Training Duration: {train_time:.4f} seconds")
print(f"Testing Latency:   {test_time:.4f} seconds")