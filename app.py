# app.py
from flask import Flask, render_template
import os
from config import Database  # Your DB helper; must not connect at import time

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Create app at module level so Gunicorn can load `app:app`
app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

# Read secret from environment in production
app.secret_key = os.environ.get("SECRET_KEY", "dev-supersecretkey")

# Import Blueprints (import after app creation)
from routes.customers import customers_bp
from routes.products import products_bp
from routes.invoices import invoices_bp

# Register Blueprints
app.register_blueprint(customers_bp)
app.register_blueprint(products_bp)
app.register_blueprint(invoices_bp)


# Home Route with dynamic stats
@app.route("/")
def index():
    db = Database()
    db.connect()

    # Fetch counts
    total_customers = db.fetch_one("SELECT COUNT(*) AS count FROM dbo.customers")
    total_products = db.fetch_one("SELECT COUNT(*) AS count FROM dbo.products")
    total_invoices = db.fetch_one("SELECT COUNT(*) AS count FROM dbo.invoices")

    # Extract counts safely
    total_customers = total_customers["count"] if total_customers else 0
    total_products = total_products["count"] if total_products else 0
    total_invoices = total_invoices["count"] if total_invoices else 0

    db.close()

    return render_template(
        "index.html",
        total_customers=total_customers,
        total_products=total_products,
        total_invoices=total_invoices,
    )


# Local run (ignored by Gunicorn/Render)
if __name__ == "__main__":
    app.run(debug=True)
