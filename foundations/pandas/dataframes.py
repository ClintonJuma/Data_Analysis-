import pandas as pd

data = {
    "calories": [420, 380, 390],
    "duration": [50, 40, 45],
}

df = pd.DataFrame(data, index=["day1", "day2", "day3"])
print(df)
print(df.loc[["day1", "day3"]])

# Load an external CSV file.
dataset = pd.read_csv("data.csv")
print(dataset.head())
print(dataset.tail())
print(dataset.to_string())
