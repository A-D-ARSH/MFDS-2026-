import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# 1. LOAD THE DATA
file = "Coffee_Chain_Sales .csv"
df = pd.read_csv(file)

print("Rows and columns:", df.shape)
print("\nColumn types:")
print(df.dtypes)

# 2. CLEAN MISSING VALUES AND DUPLICATES
print("\nMissing values per column:")
print(df.isnull().sum())

print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()

# Fill missing numbers with the middle value (median)
numeric_cols = ["Sales", "Profit", "Cogs", "Total_expenses", "Margin", "Inventory Margin"]
for col in numeric_cols:
  if col in df.columns:
    df[col] = df[col].fillna(df[col].median())

# 3. BASIC SUMMARY STATS
print("\nSummary statistics:")
print(df.describe())

for col in ["Sales", "Profit", "Cogs"]:
  if col in df.columns:
    print(f"\n--- {col} ---")
    print("Mean:", round(df[col].mean(), 2))
    print("Median:", round(df[col].median(), 2))
    print("Min:", df[col].min())
    print("Max:", df[col].max())


# A. Bar Chart: Count of rows in each Market
market_counts = df["Market"].value_counts()
plt.figure(figsize=(8, 4))
plt.bar(market_counts.index, market_counts.values)
plt.title("Transactions by Market")
plt.xlabel("Market")
plt.ylabel("Count")
plt.show()


#  Histogram
plt.figure(figsize=(8, 4))
plt.hist(df["Sales"], bins=20)
plt.title("Distribution of Sales")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.show()

# bar charr
state_counts = df["State"].value_counts()
plt.figure(figsize=(10, 4))
plt.bar(state_counts.index, state_counts.values)
plt.title("Transactions by State")
plt.xlabel("State")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()



# F. Box Plot: Spread and outliers for Sales, Profit, and Cogs
plt.figure(figsize=(8, 4))
sns.boxplot(data=df[["Sales", "Profit", "Cogs"]])
plt.title("Box Plots for Sales, Profit, and Cogs")
plt.show()

# G. Scatter Plot: Sales vs. Profit
plt.figure(figsize=(8, 5))
plt.scatter(df["Sales"], df["Profit"])
plt.title("Sales vs. Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()


plt.figure(figsize=(8, 4))
sns.boxplot(data=df, x="Market", y="Sales")
plt.title("Sales by Market")
plt.show()