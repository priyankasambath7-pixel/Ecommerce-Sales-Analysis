import pandas as pd
df = pd.read_csv("SampleSuperstore.csv")
print(df.head())
import pandas as pd

df = pd.read_csv("SampleSuperstore.csv")

print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Info:")
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

df.drop_duplicates(inplace=True)

print("\nAfter Removing Duplicates:")
print(df.shape)

print("\nTotal Sales:")
print(df["Sales"].sum())

print("\nTotal Profit:")
print(df["Profit"].sum())

print(df[["Sales", "Profit"]].head())

top_categories = df.groupby("Category")["Sales"].sum()

print("\nSales by Category:")
print(top_categories)

region_sales = df.groupby("Region")["Sales"].sum()

print(region_sales)

import matplotlib.pyplot as plt

category_sales = df.groupby("Category")["Sales"].sum()

category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()

plt.show()