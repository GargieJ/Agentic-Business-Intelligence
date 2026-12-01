import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.analytics.metrics import get_monthly_revenue

for month, revenue in get_monthly_revenue():
    print(month, round(revenue, 2))