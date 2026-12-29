import pandas as pd

data = {
    "Name": ["Tom", "James", "Ricky", "Vin", "Steve", "Smith", "Jack", "Lee", "David", "Gasper", "Betina", "Andres"],
    "Age": [25, 26, 25, 23, 30, 29, 23, 34, 40, 30, 51, 46],
    "Rating": [4.23, 3.24, 3.98, 2.56, 3.20, 4.60, 3.80, 3.78, 2.98, 4.80, 4.10, 3.65],
}

df = pd.DataFrame(data)
print(df.info())
print("Mean age:", df["Age"].mean())
print("Median rating:", df["Rating"].median())
print("Age standard deviation:", df["Age"].std())
print(df.describe(include="all"))
