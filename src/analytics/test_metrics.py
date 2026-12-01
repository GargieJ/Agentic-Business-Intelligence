import sys
from pathlib import Path



sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.analytics.metrics import (
    get_revenue,
    get_order_count,
    get_avg_review_score,
    get_late_delivery_count,

)

print("Revenue:", get_revenue())
print("Orders:", get_order_count())
print("Average Review:", get_avg_review_score())
print("Late Deliveries:", get_late_delivery_count())