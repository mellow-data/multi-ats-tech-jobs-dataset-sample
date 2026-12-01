"""Load the sample Parquet table into pandas."""

import pandas as pd

df = pd.read_parquet('data/sample.parquet')
print(df.shape)
print(df.head(5))
