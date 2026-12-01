import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from src.db import engine
import glob
import os

for file in glob.glob("data/raw/*.csv"):
    df = pd.read_csv(file)
    table_name = (
        os.path.basename(file)
        .replace(".csv", "")
        .replace("olist_", "")
        .replace("_dataset", "")
    )
    df.to_sql(table_name, engine, if_exists="replace", index=False)
    print(f"Loaded {table_name}: {len(df)} rows")