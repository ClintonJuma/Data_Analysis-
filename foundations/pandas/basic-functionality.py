import pandas as pd
import numpy as np

series = pd.Series(np.random.randn(4), index=("a", "b", "c", "d"))
print(series)
print("Axes:", series.axes)
print("Is empty:", series.empty)
print("Dimensions:", series.ndim)
print("Size:", series.size)
print("Values:", series.values)
print("First two values:")
print(series.head(2))
