"""
SELF-ASSESSMENT REFLECTION
1. Boolean filter: A boolean filter checks every row in a DataFrame against a 
   True/False condition (like region == 'South') and returns a new table 
   containing only the rows where the condition is True.

2. df["revenue"] vs. df[["revenue"]]: Single brackets return a 1D pandas Series 
   (a single column of values), while double brackets return a 2D pandas 
   DataFrame (a table with one column). This matters when passing data to functions 
   that strictly expect a 2D table or when selecting multiple columns at once.

3. Why pandas over Excel: Pandas automates repetitive steps in a reproducible 
   script and handles large datasets (thousands or millions of rows) cleanly 
   without crashing, slowing down, or risking accidental manual edits to the raw data.
"""

import pandas as pd

# --- Exercise 1 ---
df = pd.read_csv('data/retail_sales.csv')
print("--- Exercise 1 ---")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Dtypes:\n", df.dtypes)

# --- Exercise 2 ---
south = df[df['region'] == 'South']
print("\n--- Exercise 2 ---")
print("South row count:", len(south))
print(south.head())

# --- Exercise 3 ---
print("\n--- Exercise 3 ---")
print(df.sort_values('revenue', ascending=False).head(5))

# --- Exercise 4 ---
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print("\n--- Exercise 4 ---")
print("Big South row count:", len(big_south))
print(big_south.head())

# --- Exercise 5 ---
df['per_unit'] = df['revenue'] / df['quantity']
print("\n--- Exercise 5 ---")
print(df.head())
print("Mean per-unit price:", df['per_unit'].mean())

# --- Exercise 6 ---
print("\n--- Exercise 6 ---")
print("Unique regions:", df['region'].unique())
print(df['region'].value_counts())

# --- Exercise 7 ---
subset_df = df[['region', 'product', 'revenue']]
print("\n--- Exercise 7 ---")
print("Subset shape:", subset_df.shape)

# --- Exercise 8 ---
df.to_csv('data/explored.csv', index=False)
print("\n--- Exercise 8 ---")
print("Saved data/explored.csv successfully!")