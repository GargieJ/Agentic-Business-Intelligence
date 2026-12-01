from sqlalchemy import text
from src.db import engine

def get_revenue():
    query = """
    SELECT SUM(price) AS total_revenue
    FROM order_items
    """
    with engine.connect() as connection:
        return connection.execute(text(query)).scalar()

def get_order_count():
    query = """
    SELECT COUNT(*) FROM orders
    """
    with engine.connect() as connection:
        return connection.execute(text(query)).scalar()

def get_avg_review_score():
    query = """
    SELECT AVG(review_score)
    FROM order_reviews
    """
    with engine.connect() as connection:
        return connection.execute(text(query)).scalar()
def get_late_delivery_count():
    query = """
    SELECT COUNT(*)
    FROM orders
    WHERE order_delivered_customer_date > order_estimated_delivery_date
    """
    with engine.connect() as connection:
        return connection.execute(text(query)).scalar()
def get_top_sellers_by_revenue():
    query = """
    SELECT seller_id, SUM(price) AS revenue
    FROM order_items
    GROUP BY seller_id
    ORDER BY revenue DESC
    LIMIT 10
    """
    with engine.connect() as connection:
        return connection.execute(text(query)).fetchall()
def get_monthly_revenue():
    query = """
    SELECT
        DATE_TRUNC('month', o.order_purchase_timestamp::timestamp) AS month,
        SUM(oi.price) AS revenue
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY month
    ORDER BY month
    """
    with engine.connect() as connection:
        return connection.execute(text(query)).fetchall()