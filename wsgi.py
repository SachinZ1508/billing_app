# wsgi.py
from app import create_app

# Expose the WSGI callable as a module-level variable named "app"
app = create_app()
