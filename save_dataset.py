from ucimlrepo import fetch_ucirepo
import pandas as pd

# Fetch the exact 11,055 instance phishing dataset (UCI ID 327)
phishing_data = fetch_ucirepo(id=327)

# Combine features and targets
df = pd.concat([phishing_data.data.features, phishing_data.data.targets], axis=1)

# Save it directly to your folder as a clean CSV
df.to_csv('phishing_dataset.csv', index=False)
print(f"Saved successfully! Dataset shape: {df.shape}")