import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create images folder
os.makedirs("images", exist_ok=True)

print("="*60)
print("LOADING DATASETS")
print("="*60)

apps = pd.read_csv("dataset/apps.csv")
reviews = pd.read_csv("dataset/user_reviews.csv")

# ---------------------------
# DATA CLEANING
# ---------------------------

print("\nDataset Shape Before Cleaning:")
print(apps.shape)

apps.drop_duplicates(inplace=True)

apps["Rating"] = pd.to_numeric(apps["Rating"], errors="coerce")

apps["Reviews"] = pd.to_numeric(apps["Reviews"], errors="coerce")

apps["Installs"] = (
    apps["Installs"]
    .astype(str)
    .str.replace(",", "", regex=False)
    .str.replace("+", "", regex=False)
)
apps["Installs"] = pd.to_numeric(apps["Installs"], errors="coerce")

apps["Price"] = (
    apps["Price"]
    .astype(str)
    .str.replace("$", "", regex=False)
)
apps["Price"] = pd.to_numeric(apps["Price"], errors="coerce")

apps.dropna(subset=["Rating"], inplace=True)
apps.to_csv("dataset/cleaned_apps.csv", index=False)

print("\nDataset Shape After Cleaning:")
print(apps.shape)

# ---------------------------
# CATEGORY DISTRIBUTION
# ---------------------------

plt.figure(figsize=(10,6))

apps["Category"].value_counts().head(10).plot(kind="bar")

plt.title("Top 10 App Categories")
plt.xlabel("Category")
plt.ylabel("Count")
plt.tight_layout()

plt.savefig("images/category_distribution.png")
plt.close()

# ---------------------------
# RATING DISTRIBUTION
# ---------------------------

plt.figure(figsize=(8,5))

sns.histplot(apps["Rating"], bins=20)

plt.title("Rating Distribution")

plt.tight_layout()

plt.savefig("images/rating_distribution.png")
plt.close()

# ---------------------------
# INSTALLS BY CATEGORY
# ---------------------------

top_installs = (
    apps.groupby("Category")["Installs"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,6))

top_installs.plot(kind="bar")

plt.title("Top Categories by Installs")
plt.ylabel("Installs")

plt.tight_layout()

plt.savefig("images/installs_by_category.png")
plt.close()

# ---------------------------
# PRICE DISTRIBUTION
# ---------------------------

plt.figure(figsize=(8,5))

sns.histplot(apps["Price"], bins=30)

plt.title("Price Distribution")

plt.tight_layout()

plt.savefig("images/price_distribution.png")
plt.close()

# ---------------------------
# FREE VS PAID APPS
# ---------------------------

plt.figure(figsize=(6,6))

apps["Type"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Free vs Paid Apps")

plt.ylabel("")

plt.savefig("images/free_vs_paid.png")
plt.close()

# ---------------------------
# SENTIMENT ANALYSIS
# ---------------------------

plt.figure(figsize=(6,6))

reviews["Sentiment"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Sentiment Analysis")

plt.ylabel("")

plt.savefig("images/sentiment_analysis.png")
plt.close()

# ---------------------------
# SUMMARY
# ---------------------------

print("\nAverage Rating:")
print(round(apps["Rating"].mean(),2))

print("\nTotal Apps:")
print(len(apps))

print("\nTop Categories:")
print(apps["Category"].value_counts().head())

print("\nSentiment Distribution:")
print(reviews["Sentiment"].value_counts())

print("\n✅ Analysis Completed Successfully!")
print("✅ Images saved in images folder.")