# ==========================
# Customer Churn Analysis
# ==========================

import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")

# --------------------------
# Data Cleaning
# --------------------------

print("First 5 Rows")
print(df.head())

print("\nDataset Information")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

# Fill missing values
df["TotalCharges"].fillna(df["TotalCharges"].median(), inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# --------------------------
# Basic Statistics
# --------------------------

print("\nTotal Customers:", len(df))

print("\nChurn Count")
print(df["Churn"].value_counts())

print("\nChurn Percentage")
print((df["Churn"].value_counts(normalize=True) * 100).round(2))

# --------------------------
# Chart 1: Churn Distribution
# --------------------------

plt.figure(figsize=(6,5))

df["Churn"].value_counts().plot(
    kind="bar",
    color=["green","red"]
)

plt.title("Customer Churn")
plt.xlabel("Churn")
plt.ylabel("Customers")
plt.xticks(rotation=0)
plt.show()

# --------------------------
# Chart 2: Gender vs Churn
# --------------------------

gender = pd.crosstab(df["gender"], df["Churn"])

gender.plot(kind="bar", figsize=(6,5))

plt.title("Gender vs Churn")
plt.xlabel("Gender")
plt.ylabel("Customers")
plt.xticks(rotation=0)
plt.show()

# --------------------------
# Chart 3: Contract Type
# --------------------------

contract = pd.crosstab(df["Contract"], df["Churn"])

contract.plot(kind="bar", figsize=(8,5))

plt.title("Contract Type vs Churn")
plt.xlabel("Contract")
plt.ylabel("Customers")
plt.xticks(rotation=20)
plt.show()

# --------------------------
# Chart 4: Payment Method
# --------------------------

payment = pd.crosstab(df["PaymentMethod"], df["Churn"])

payment.plot(kind="bar", figsize=(10,5))

plt.title("Payment Method vs Churn")
plt.xlabel("Payment Method")
plt.ylabel("Customers")
plt.xticks(rotation=25)
plt.show()

# --------------------------
# Chart 5: Monthly Charges
# --------------------------

plt.figure(figsize=(8,5))

plt.hist(df["MonthlyCharges"], bins=20)

plt.title("Monthly Charges Distribution")
plt.xlabel("Monthly Charges")
plt.ylabel("Customers")

plt.show()

# --------------------------
# Chart 6: Tenure Distribution
# --------------------------

plt.figure(figsize=(8,5))

plt.hist(df["tenure"], bins=20)

plt.title("Customer Tenure")
plt.xlabel("Months")
plt.ylabel("Customers")

plt.show()

# --------------------------
# Average Monthly Charges
# --------------------------

print("\nAverage Monthly Charges by Churn")

print(df.groupby("Churn")["MonthlyCharges"].mean())

# --------------------------
# Average Total Charges
# --------------------------

print("\nAverage Total Charges by Churn")

print(df.groupby("Churn")["TotalCharges"].mean())

# --------------------------
# Senior Citizen vs Churn
# --------------------------

senior = pd.crosstab(df["SeniorCitizen"], df["Churn"])

senior.plot(kind="bar", figsize=(6,5))

plt.title("Senior Citizen vs Churn")
plt.xlabel("Senior Citizen")
plt.ylabel("Customers")
plt.xticks(rotation=0)

plt.show()

print("\nAnalysis Completed Successfully!")