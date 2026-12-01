import pandas as pd
import glob
import os

for file in glob.glob("data/raw/*.csv"):
    df = pd.read_csv(file)
    print(f"\n{'='*50}")
    print("FILE:", os.path.basename(file))
    print("ROWS:", len(df))
    print("COLUMNS:", list(df.columns))
    print(df.head(2))