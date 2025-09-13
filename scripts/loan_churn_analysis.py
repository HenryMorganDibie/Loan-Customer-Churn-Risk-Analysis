import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix, classification_report
from imblearn.over_sampling import SMOTE
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style='whitegrid', palette='muted', font_scale=1.1)

# --- 1. Data Loading and Initial Exploration ---
print("--- Loading Data ---")
try:
    LoanInfo = pd.read_excel("data\LoanInformation.xlsx")
except FileNotFoundError:
    print("Error: 'LoanInformation.xlsx' not found. Please make sure the file is in the correct directory.")
    exit()

print("Initial DataFrame Info:")
LoanInfo.info()
print("\nMissing values:\n", LoanInfo.isnull().sum())

# --- 2. Data Cleaning and Feature Engineering ---
print("\n--- Cleaning Data and Engineering Features ---")

# Drop rows with NaNs in key columns
LoanInfo.dropna(subset=['Ref_New', 'LoanId', 'Phone'], inplace=True)

# Create the 'is_churned' target variable
customer_loan_counts = LoanInfo.groupby('Phone')['LoanId'].nunique()
single_loan_customers = customer_loan_counts[customer_loan_counts == 1].index

churned_customers = LoanInfo[(LoanInfo['Phone'].isin(single_loan_customers)) & 
                              (LoanInfo['Loan Status'] == 'Fully Recovered')]

LoanInfo['is_churned'] = LoanInfo['Phone'].isin(churned_customers['Phone']).astype(int)

# Create the 'loan_age_days' feature
LoanInfo['Date'] = pd.to_datetime(LoanInfo['Date'])
most_recent_date = LoanInfo['Date'].max()
LoanInfo['loan_age_days'] = (most_recent_date - LoanInfo['Date']).dt.days

# Drop irrelevant columns
LoanInfo.drop(columns=['Total Amount Refunded', 'Manufacturer', 'Address'], inplace=True, errors='ignore')

# --- 3. RFM Analysis and One-Hot Encoding ---
print("\n--- Performing RFM Analysis and One-Hot Encoding ---")

# Ensure the Phone column is a string for consistent merging
LoanInfo['Phone'] = LoanInfo['Phone'].astype(str)

rfm_df = LoanInfo.groupby('Phone').agg(
    recency_days=('Date', lambda x: (most_recent_date - x.max()).days),
    frequency_score=('OrderId', 'count'),
    monetary_score=('Loan Amount', 'sum')).reset_index()

# Merge the RFM scores back to the main DataFrame
LoanInfo = pd.merge(LoanInfo, rfm_df, on='Phone', how='left')

# Handle categorical data by one-hot encoding
top_10_brands = LoanInfo.groupby('Brand')['is_churned'].mean().sort_values(ascending=False).head(10).index
top_10_states = LoanInfo.groupby('State')['is_churned'].mean().sort_values(ascending=False).head(10).index

for brand in top_10_brands:
    LoanInfo[f'Brand_{brand}'] = (LoanInfo['Brand'] == brand).astype(int)
for state in top_10_states:
    LoanInfo[f'State_{state}'] = (LoanInfo['State'] == state).astype(int)

# --- 4. Model Building ---
print("\n--- Building and Evaluating the Model ---")
features = ['recency_days', 'frequency_score', 'monetary_score', 'Loan Amount', 'Total Interest Charged', 'loan_age_days']
all_features = features + [f'Brand_{b}' for b in top_10_brands] + [f'State_{s}' for s in top_10_states]

# Define features (X) and target (y)
X = LoanInfo[all_features]
y = LoanInfo['is_churned']

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Scale numerical features
numerical_features = ['recency_days', 'frequency_score', 'monetary_score', 'Loan Amount', 'Total Interest Charged', 'loan_age_days']
scaler = StandardScaler()
X_train[numerical_features] = scaler.fit_transform(X_train[numerical_features])
X_test[numerical_features] = scaler.transform(X_test[numerical_features])

# Address class imbalance with SMOTE
smote = SMOTE(random_state=42)
X_train_resampled, y_train_resampled = smote.fit_resample(X_train, y_train)

# Train the RandomForestClassifier model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_resampled, y_train_resampled)

# --- 5. Model Evaluation ---
y_pred = model.predict(X_test)
y_pred_proba = model.predict_proba(X_test)[:, 1]

print("\n--- Classification Report ---")
print(classification_report(y_test, y_pred))

# --- 6. Creating the Final Actionable List ---
print("\n--- Creating Actionable Customer List ---")
at_risk_df = X_test.copy()
at_risk_df['predicted_churn_probability'] = y_pred_proba

# Merge with the original data to get phone numbers
at_risk_df = at_risk_df.merge(LoanInfo[['Phone', 'State', 'Brand']], left_index=True, right_index=True, how='left')
at_risk_df.drop_duplicates(subset='Phone', keep='first', inplace=True)

# Sort by predicted probability to target the highest-risk customers
at_risk_df.sort_values(by='predicted_churn_probability', ascending=False, inplace=True)

print("\n--- Top 10 At-Risk Customers ---")
print(at_risk_df[['Phone', 'predicted_churn_probability', 'State', 'Brand']].head(10))

# --- 7. Export for Power BI ---
print("\n--- Exporting to CSV for Power BI ---")
at_risk_df.to_csv('at_risk_customers_final.csv', index=False)
print("File 'at_risk_customers_final.csv' has been created successfully.")