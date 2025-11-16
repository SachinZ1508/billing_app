from flask import Flask, render_template
import os
from config import Database  # Import your DB class

def create_app():
    base_dir = os.path.abspath(os.path.dirname(__file__))

    app = Flask(
        __name__,
        template_folder=os.path.join(base_dir, "templates"),
        static_folder=os.path.join(base_dir, "static")
    )
    app.secret_key = "supersecretkey"  # Needed for flash messages

    # Import Blueprints
    from routes.customers import customers_bp
    from routes.products import products_bp
    from routes.invoices import invoices_bp

    # Register Blueprints
    app.register_blueprint(customers_bp)
    app.register_blueprint(products_bp)
    app.register_blueprint(invoices_bp)

    # Home Route with dynamic stats
    @app.route('/')
    def index():
        db = Database()
        db.connect()

        # Fetch counts
        total_customers = db.fetch_one("SELECT COUNT(*) AS count FROM dbo.customers")
        total_products = db.fetch_one("SELECT COUNT(*) AS count FROM dbo.products")
        total_invoices = db.fetch_one("SELECT COUNT(*) AS count FROM dbo.invoices")

        # Extract counts safely
        total_customers = total_customers['count'] if total_customers else 0
        total_products = total_products['count'] if total_products else 0
        total_invoices = total_invoices['count'] if total_invoices else 0

        db.close()

        return render_template(
            'index.html',
            total_customers=total_customers,
            total_products=total_products,
            total_invoices=total_invoices
        )

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
