from flask import Flask, render_template
from flask import request
import requests
app = Flask(__name__)
from dotenv import load_dotenv
import os       
# Load environment variables from .env file
load_dotenv()   
DATABASE_URL = os.getenv("DATABASE_URL")
@app.route("/")
def home():
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("SELECT * FROM sales_product ORDER BY order_date DESC;")
        sales = cur.fetchall()

        cur.execute("SELECT SUM(sales_amount) FROM sales_product;")
        revenue = cur.fetchone()[0] or 0

        cur.execute("SELECT COUNT(*) FROM sales_product;")
        orders = cur.fetchone()[0]

        cur.close()
        conn.close()

        return render_template("index.html", sales=sales, revenue=revenue, orders=orders)

    except Exception as e:
        return f"Error: {e}"

@app.route("/convert", methods=["POST"])
def convert():
    celsius = request.form["celsius"]

    # call your API running on port 5001
    response = requests.post(
        "http://127.0.0.1:5001/convert",
        json={"celsius": celsius}
    )

    result = response.json()
    fahrenheit = result["fahrenheit"]

    return f"Fahrenheit: {fahrenheit}"
    

if __name__ == "__main__":
    app.run(debug=True)