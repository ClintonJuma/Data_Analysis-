import pandas as pd

df = pd.read_csv("data.csv")
print(df.info())

# Drop rows containing missing values.
complete_rows = df.dropna()
print(complete_rows.info())

# Fill missing values in the working DataFrame.
df.fillna(130, inplace=True)
print(df.info())
