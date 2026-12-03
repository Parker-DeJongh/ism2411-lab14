#I had ChatGPT help me understand how to use some of the pandas functions and understand how to read the terminal.

# Reflection
# 1. The most ambiguous decision was whether to drop or keep rows with missing
#values. I dropped rows missing order_id or order_date since those fields 
#seem necessary to identify and track an order. I filled missing quantity_sold
#values with the mean so I could keep those rows. The additional information 
#that I would want with real data is to know whay that data and infromation is missing.

# 2. I added comments to explain my decisions and reasoning for each step of the cleaning process.

# 3. The most surprising thing was that quantity_sold had a maximum of 9999,
#even though the median was only 3. This looked like a placeholder or data
#entry error. I also noticed negative unit prices and revenue, which may
#represent returns or adjustments and should be investigated.

import pandas as pd

print("--- Exercise 1 ---")

df = pd.read_csv("data/messy_sales.csv")

print(df.info())

print(df.isnull().sum())

# 1.) The customer ID has 362 missing values.
# 2.) The order ID has 31 missing values.
# 3.) The unit price is being stored as a string instead
# of a numeric data type.


print("--- Exercise 2 ---")

df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())


print("--- Exercise 3 ---")

print("Shape before:", df.shape)

# Drop rows missing order_id or order_date because these
# are essential for identifying and tracking orders.
df = df.dropna(subset=["order_id", "order_date"])

print("Shape after:", df.shape)

# Fill missing quantity_sold values with the column mean
# because quantity_sold is numeric and has relatively
# few missing values.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

print(df.isnull().sum())


print("--- Exercise 4 ---")

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("Dates converted to NaT:", df["order_date"].isna().sum())

# Remove dollar signs and commas so unit_price can be
# converted into a numeric data type.
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)

df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)

df["unit_price"] = df["unit_price"].astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue so we can analyze sales in Lab 15.
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)


print("--- Exercise 5 ---")

print("Duplicate rows:", df.duplicated().sum())

# Remove duplicate rows so the same sale is not counted twice.
df = df.drop_duplicates()

print("Shape:", df.shape)


print("--- Exercise 6 ---")

print(df.describe())

# The maximum quantity_sold of 9999 is suspiciously high
# compared to the median. This is a placeholder or
# data-entry error, not a realistic sale quantity.

# Negative unit prices and revenues may look suspicious,
# but they represent customer returns. These should be kept
# because they reflect money returned to customers.

print("Rows with quantity_sold == 9999:", (df["quantity_sold"] == 9999).sum())

# Remove orders with a quantity of 9999 because they are
# data-entry errors that would distort our revenue analysis.
df = df[df["quantity_sold"] != 9999]

print("Shape:", df.shape)


print("--- Exercise 7 ---")

df.to_csv("data/clean_sales.csv", index=False)

clean_df = pd.read_csv("data/clean_sales.csv")
print(clean_df.info())

# Reload using parse_dates because CSV files do not
# preserve the datetime data type.
clean_df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(clean_df.info())
