# Copilot Instructions for billing_app

## Project Overview
- This is a Flask-based web application for managing customer billing.
- The main entry point is `app.py`.
- Database access is abstracted via the `Database` class in `config.py`.
- Customer-related routes are implemented in `routes/customers.py`.
- HTML templates are in the `templates/` directory; static assets go in `static/`.

## Key Architectural Patterns
- **Blueprints:** All customer routes are grouped in a Flask Blueprint (`customers_bp` in `routes/customers.py`).
- **Database Access:** Use the `Database` class for all DB operations. Always call `connect()` before queries and `close()` after.
- **Templates:** Use Jinja2 templates for rendering HTML. Example: `add_customer.html`, `view_customers.html`.
- **API Responses:** For JSON APIs, use `jsonify`. For web pages, use `render_template`.
- **Form Handling:** Accept both JSON and form-encoded data in POST endpoints (see `/customers/add`).

## Developer Workflows
- **Run the app:**
  ```powershell
  python app.py
  ```
- **Dependencies:**
  - Install with: `pip install -r requirements.txt`
- **Database:**
  - Schema is not auto-managed; ensure the `customers` table exists before running.
- **Testing:**
  - No explicit test suite is present. Add tests in a `tests/` directory if needed.

## Project Conventions
- Use parameterized queries (with `?` placeholders) to prevent SQL injection.
- All new routes should be added as Blueprints in `routes/`.
- Keep business logic out of route handlers; use helper functions or models if logic grows.
- Use snake_case for Python variables and functions.

## Integration Points
- No external APIs are called by default.
- All DB access is via the `Database` class; do not access the DB directly.

## Example: Adding a Customer
- POST to `/customers/add` with JSON or form data: `{ "name": "Alice", "email": "alice@example.com", ... }`
- Success returns an HTML confirmation and a link to `/customers/view`.

## Key Files
- `app.py`: App entry point, Flask app setup
- `config.py`: Database connection logic
- `routes/customers.py`: Customer CRUD endpoints
- `templates/`: HTML templates

---

For questions or unclear patterns, review the above files or ask for clarification.
