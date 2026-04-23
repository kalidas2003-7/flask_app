from flask import Flask, render_template
import psycopg2
from dotenv import load_dotenv
import os

app = Flask(__name__)

# Load environment variables
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")


# 🔌 Database connection
def get_db_connection():
    if not DATABASE_URL:
        raise Exception("DATABASE_URL not set")
    return psycopg2.connect(DATABASE_URL)


# 🏠 Dashboard Route
@app.route("/")
def home():
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        # Fetch sales data
        cur.execute("SELECT * FROM sales_product ORDER BY order_date DESC;")
        sales = cur.fetchall()

        # Total revenue
        cur.execute("SELECT SUM(sales_amount) FROM sales_product;")
        revenue = cur.fetchone()[0] or 0

        # Total orders
        cur.execute("SELECT COUNT(*) FROM sales_product;")
        orders = cur.fetchone()[0]

        cur.close()
        conn.close()

        return render_template(
            "index.html",
            sales=sales,
            revenue=revenue,
            orders=orders
        )

    except Exception as e:
        return f"Error: {e}"


if __name__ == "__main__":
    app.run(debug=True)