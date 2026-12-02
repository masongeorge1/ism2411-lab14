# lab 14 reflection

# 1. i think filling missing values is the hardest decision
# because it could change the results. i would want to know
# why the values are missing before filling them.

# 2. yes, my comments explain why i made each decision
# and not just what the code does.

# 3. i didnt expect there to be a quantity of 9999.
# it showed me how one wrong value can mess up the
# average and other statistics.

import pandas as pd

# exercise 1 - inspect the data
df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())
# i noticed customer id is missing 362 values (7.54%)
# region is missing 111 values (2.31%)
# quantity sold is missing 94 values (1.96%)
# unit price is a string when it should be a float

# exercise 2 - fix column names
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

# exercise 3 - handle missing values
print("before:", df.shape)

# fill missing quantities with the mean so i can keep the orders
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# drop rows without an order id or date because i cant track them
df = df.dropna(subset=["order_id", "order_date"])

print("after:", df.shape)
print(df.isnull().sum())

# exercise 4 - fix types

# i converted dates so they can be used for analysis
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("invalid dates:", df["order_date"].isnull().sum())

# i removed dollar signs and commas so prices can be numbers
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False).astype(float)

# i converted quantity to an integer because products are counted in whole numbers
df["quantity_sold"] = df["quantity_sold"].astype(int)

# i added revenue to see how much money each order made
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

# exercise 5 - check duplicates
print("duplicates:", df.duplicated().sum())

# i removed duplicates so the same sale isnt counted twice
df = df.drop_duplicates()

print("shape after duplicates:", df.shape)

# exercise 6 - describe the data
print(df.describe())

# i noticed negative revenue which could be from customer returns
# i noticed a max quantity of 9999 which is probably a placeholder

# i removed quantities of 9999 because they arent real orders
df = df[df["quantity_sold"] != 9999]

# i kept negative revenue because returns are real transactions
print("shape after removing errors:", df.shape)

# exercise 7 - save the cleaned data

# i saved the clean data without the extra index column
df.to_csv("data/clean_sales.csv", index=False)

# i reloaded the file to check the data types
clean_df = pd.read_csv("data/clean_sales.csv")
clean_df.info()

# i used parse_dates because csv files dont save date types
clean_df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
clean_df.info()

print("final shape:", clean_df.shape)