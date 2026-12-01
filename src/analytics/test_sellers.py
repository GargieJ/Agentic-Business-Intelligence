import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.analytics.metrics import get_top_sellers_by_revenue

for seller, revenue in get_top_sellers_by_revenue():
    print(seller, round(revenue, 2))