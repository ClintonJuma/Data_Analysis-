import pandas as pd

df = pd.read_csv("wrong.csv")
print(df.info())

# Example correction for a known invalid value.
df.loc[7, "Duration"] = 45

# Remove rows outside the expected duration range.
df = df[df["Duration"] <= 120]

# Remove duplicate records.
df.drop_duplicates(inplace=True)
print(df.to_string())
