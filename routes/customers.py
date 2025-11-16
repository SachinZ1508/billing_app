# routes/customers.py
from flask import Blueprint, render_template, request, redirect, url_for, flash
from config import Database

customers_bp = Blueprint('customers', __name__, url_prefix='/customers')


# 🧩 View All Customers (with search + sort)
@customers_bp.route('/')
def view_customers():
    search = request.args.get('search', '').strip()
    sort_by = request.args.get('sort_by', 'id')

    db = Database()
    db.connect()

    base_query = "SELECT * FROM dbo.customers"
    params = []

    if search:
        base_query += " WHERE name LIKE ? OR email LIKE ? OR phone LIKE ?"
        params = [f"%{search}%", f"%{search}%", f"%{search}%"]

    # Safe sorting only by known columns
    if sort_by not in ['id', 'name', 'email', 'phone']:
        sort_by = 'id'

    base_query += f" ORDER BY {sort_by} ASC"

    customers = db.fetch_all(base_query, params)
    db.close()

    # Render the modernized view_customers template
    return render_template(
        'view_customers.html',
        customers=customers,
        search=search,
        sort_by=sort_by
    )


# 🧩 Add Customer
@customers_bp.route('/add', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form.get('email')
        phone = request.form.get('phone')
        address = request.form.get('address')

        db = Database()
        db.connect()
        query = """
            INSERT INTO dbo.customers (name, email, phone, address)
            VALUES (?, ?, ?, ?)
        """
        db.execute_query(query, [name, email, phone, address])
        db.close()

        flash('✅ Customer added successfully!', 'success')
        return redirect(url_for('customers.view_customers'))

    # Render modern add/edit form
    return render_template('add_customers.html', action="Add", customer=None)


# 🧩 Edit Customer
@customers_bp.route('/edit/<int:customer_id>', methods=['GET', 'POST'])
def edit_customer(customer_id):
    db = Database()
    db.connect()

    if request.method == 'POST':
        name = request.form['name']
        email = request.form.get('email')
        phone = request.form.get('phone')
        address = request.form.get('address')

        query = """
            UPDATE dbo.customers
            SET name = ?, email = ?, phone = ?, address = ?
            WHERE id = ?
        """
        db.execute_query(query, [name, email, phone, address, customer_id])
        db.close()

        flash('✏️ Customer updated successfully!', 'success')
        return redirect(url_for('customers.view_customers'))

    query = "SELECT * FROM dbo.customers WHERE id = ?"
    customer = db.fetch_one(query, [customer_id])
    db.close()

    # Render modern add/edit form
    return render_template('add_customers.html', action="Edit", customer=customer)


# 🧩 Delete Customer
@customers_bp.route('/delete/<int:customer_id>')
def delete_customer(customer_id):
    db = Database()
    db.connect()
    query = "DELETE FROM dbo.customers WHERE id = ?"
    db.execute_query(query, [customer_id])
    db.close()

    flash('🗑️ Customer deleted successfully!', 'success')
    return redirect(url_for('customers.view_customers'))
