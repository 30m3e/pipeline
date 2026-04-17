import sys

import pandas as pd

import pyarrow

print ("argument: ", sys.argv)

month = int(sys.argv[1])

df = pd.DataFrame({"day": [1,2], "num_passengers": [10, 15]})

df['month'] = month

print(df.head())

df.to_parquet(f"output_{month}.parquet")