"""
Day 3 Activity: Use lambda and .apply() to clean a dataset.
Tasks:
1) Clean price (remove $ and commas)
2) Fill missing quantity with 0
3) Create total = price * quantity
4) Categorize price: low / med / high
"""


import pandas as pd

raw = {
    "product": ["Widget A", "Widget B", "Widget C"],
    "price": ["$1,234.50", "$567.89", "$2,345.00"],
    "quantity": [10, 5, None],
}

df = pd.DataFrame(raw)

df['price']=df['price'].apply(lambda x:float(x.replace("$","").replace(",","")))



df["quantity"]=df["quantity"].apply(lambda x:0 if pd.isna(x) else x)


df['quantity']=df['quantity'].astype(float)
df['total']=df["price"]+df["quantity"]

df["price_category"]=df["price"].apply(lambda x:"high" if x > 1500 else("low" if x<600  else "med"))
print(df)



