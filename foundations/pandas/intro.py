import pandas as pd

dataset = {
    "cars": ["BMW", "Volvo", "Ford"],
    "passings": [3, 7, 2],
}

dataframe = pd.DataFrame(dataset)
print(dataframe)
print("Pandas version:", pd.__version__)
