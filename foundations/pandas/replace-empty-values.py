import pandas as pd

df = pd.read_csv("data.csv")
df.fillna(130, inplace=True)
print(df.info())

# Compare common replacement strategies.
dataset = pd.read_csv("data.csv")
calories_mean = dataset["Calories"].mean()
maxpulse_mode = dataset["Maxpulse"].mode()
duration_median = dataset["Duration"].median()

print("Calories mean:", calories_mean)
print("Maxpulse mode:", maxpulse_mode)
print("Duration median:", duration_median)

dataset["Calories"] = dataset["Calories"].fillna(calories_mean)
print(dataset.info())
