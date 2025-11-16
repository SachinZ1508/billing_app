from flask import Blueprint, render_template, request, redirect, url_for, flash
from config import Database

invoices_bp = Blueprint('invoices', __name__, url_prefix='/invoices')


@invoices_bp.route('/')
def view_invoices():
    db = Database()
    db.connect()

    invoices = db.fetch_all("""
        SELECT i.id, i.customer_id, c.name AS customer_name, i.[date], i.total, i.status
        FROM dbo.invoices i
        LEFT JOIN dbo.customers c ON i.customer_id = c.id
        ORDER BY i.[date] DESC
    """)

    invoices_list = []
    for inv in invoices:
        inv_dict = dict(inv)
        line_items = db.fetch_all("""
            SELECT product_name, quantity, price, total
            FROM dbo.invoice_items
            WHERE invoice_id = ?
        """, [inv_dict['id']])
        inv_dict['line_items'] = [dict(it) for it in line_items] if line_items else []
        invoices_list.append(inv_dict)

    db.close()
    return render_template('view_invoices.html', invoices=invoices_list)


@invoices_bp.route('/add', methods=['GET', 'POST'])
def add_invoice():
    db = Database()
    db.connect()

    customers = db.fetch_all("SELECT id, name FROM dbo.customers ORDER BY name")
    products = db.fetch_all("SELECT id, name, price, stock FROM dbo.products ORDER BY name")

    if request.method == 'POST':
        customer_id = request.form.get('customer_id')
        status = request.form.get('status', 'unpaid')

        product_ids = request.form.getlist('product_id[]')
        product_names = request.form.getlist('product_name[]')
        quantities = request.form.getlist('quantity[]')
        prices = request.form.getlist('price[]')

        invoice_total = 0
        items = []

        for pid, pname, qty, pr in zip(product_ids, product_names, quantities, prices):
            q = int(qty or 0)
            p = float(pr or 0)
            total = round(q * p, 2)
            invoice_total += total
            items.append({
                'product_id': int(pid) if pid else None,
                'product_name': pname,
                'quantity': q,
                'price': p,
                'total': total
            })

        # Insert invoice and get inserted ID
        insert_invoice_q = """
            INSERT INTO dbo.invoices (customer_id, total, status)
            OUTPUT INSERTED.id
            VALUES (?, ?, ?)
        """
        row = db.fetch_one(insert_invoice_q, [customer_id, round(invoice_total, 2), status])
        invoice_id = row['id'] if row and 'id' in row else None

        if invoice_id:
            for it in items:
                db.execute_query("""
                    INSERT INTO dbo.invoice_items
                    (invoice_id, product_id, product_name, quantity, price, total)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, [invoice_id, it['product_id'], it['product_name'], it['quantity'], it['price'], it['total']])

        db.close()
        flash('✅ Invoice created successfully!', 'success')
        return redirect(url_for('invoices.view_invoices'))

    db.close()
    return render_template('add_invoice.html', customers=customers, products=products)


@invoices_bp.route('/view/<int:invoice_id>')
def invoice_detail(invoice_id):
    db = Database()
    db.connect()

    inv = db.fetch_one("""
        SELECT i.id, i.customer_id, c.name AS customer_name, i.[date], i.total, i.status
        FROM dbo.invoices i
        LEFT JOIN dbo.customers c ON i.customer_id = c.id
        WHERE i.id = ?
    """, [invoice_id])

    if not inv:
        db.close()
        flash('Invoice not found.', 'danger')
        return redirect(url_for('invoices.view_invoices'))

    invoice_dict = dict(inv)
    items = db.fetch_all("""
        SELECT product_name, quantity, price, total
        FROM dbo.invoice_items
        WHERE invoice_id = ?
    """, [invoice_id])
    invoice_dict['line_items'] = [dict(it) for it in items] if items else []

    db.close()
    return render_template('invoice_detail.html', invoice=invoice_dict, items=invoice_dict['line_items'])


@invoices_bp.route('/delete/<int:invoice_id>')
def delete_invoice(invoice_id):
    db = Database()
    db.connect()
    db.execute_query("DELETE FROM dbo.invoice_items WHERE invoice_id = ?", [invoice_id])
    db.execute_query("DELETE FROM dbo.invoices WHERE id = ?", [invoice_id])
    db.close()
    flash('🗑️ Invoice deleted successfully!', 'success')
    return redirect(url_for('invoices.view_invoices'))
