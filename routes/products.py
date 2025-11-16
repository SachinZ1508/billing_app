from flask import Blueprint, render_template, request, redirect, url_for
from config import Database

products_bp = Blueprint('products', __name__, url_prefix='/products')

# 🧩 View All Products (with search + sort)
@products_bp.route('/')
def view_products():
    search = request.args.get('search', '').strip()
    sort_by = request.args.get('sort_by', 'id')
    message = request.args.get('message')  # For toast notification

    db = Database()
    db.connect()

    base_query = "SELECT * FROM products"
    params = []

    if search:
        base_query += " WHERE name LIKE ? OR category LIKE ?"
        params = [f"%{search}%", f"%{search}%"]

    # Safe sorting only by known columns
    if sort_by not in ['id', 'name', 'category', 'price', 'stock']:
        sort_by = 'id'

    base_query += f" ORDER BY {sort_by} ASC"

    products = db.fetch_all(base_query, params)
    db.close()

    return render_template(
        'view_products.html',
        products=products,
        search=search,
        sort_by=sort_by,
        message=message
    )


# 🧩 Add Product
@products_bp.route('/add', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        name = request.form['name']
        category = request.form.get('category')
        price = request.form['price']
        stock = request.form['stock']

        db = Database()
        db.connect()
        query = "INSERT INTO products (name, category, price, stock) VALUES (?, ?, ?, ?)"
        db.execute_query(query, [name, category, price, stock])
        db.close()

        return redirect(url_for('products.view_products', message="✅ Product added successfully!"))

    return render_template('add_products.html', action="Add", product=None)


# 🧩 Edit Product
@products_bp.route('/edit/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):
    db = Database()
    db.connect()

    if request.method == 'POST':
        name = request.form['name']
        category = request.form.get('category')
        price = request.form['price']
        stock = request.form['stock']

        query = """
            UPDATE products
            SET name = ?, category = ?, price = ?, stock = ?
            WHERE id = ?
        """
        db.execute_query(query, [name, category, price, stock, product_id])
        db.close()

        return redirect(url_for('products.view_products', message="✅ Product updated successfully!"))

    query = "SELECT * FROM products WHERE id = ?"
    product = db.fetch_one(query, [product_id])
    db.close()

    return render_template('add_products.html', action="Edit", product=product)


# 🧩 Delete Product
@products_bp.route('/delete/<int:product_id>')
def delete_product(product_id):
    db = Database()
    db.connect()
    query = "DELETE FROM products WHERE id = ?"
    db.execute_query(query, [product_id])
    db.close()

    return redirect(url_for('products.view_products', message="🗑️ Product deleted successfully!"))
