
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("customer_churn_dataset.csv")

# Basic overview
print("Dataset shape:", df.shape)
print(df.head())

# Churn rate
churn_rate = df['churn'].mean()*100
print(f"Overall Churn Rate: {churn_rate:.2f}%")

# Customer Lifetime Value approximation
df['CLV'] = df['tenure_months'] * df['monthly_spend']

# Average CLV by churn status
print(df.groupby('churn')['CLV'].mean())

# Plot churn distribution
plt.figure()
df['churn'].value_counts().plot(kind='bar')
plt.title("Churn Distribution")
plt.xlabel("Churn (0=No, 1=Yes)")
plt.ylabel("Customers")
plt.show()

# Plot CLV distribution
plt.figure()
df['CLV'].hist(bins=20)
plt.title("Customer Lifetime Value Distribution")
plt.xlabel("CLV")
plt.ylabel("Frequency")
plt.show()
