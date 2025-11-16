"""
model.py
---------
Defines lightweight data models for Customers and Products.
Currently used as structured data references for routes,
but can easily evolve into full ORM models later.
"""

class Customer:
    def __init__(self, id=None, name=None, email=None, phone=None, address=None):
        self.id = id
        self.name = name
        self.email = email
        self.phone = phone
        self.address = address

    @classmethod
    def from_dict(cls, data):
        """Convert a dict (like from SQL fetch) into a Customer object"""
        return cls(
            id=data.get("id"),
            name=data.get("name"),
            email=data.get("email"),
            phone=data.get("phone"),
            address=data.get("address")
        )

    def to_dict(self):
        """Convert the object back into a dictionary (for JSON or SQL params)"""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "address": self.address
        }


class Product:
    def __init__(self, id=None, name=None, category=None, price=0.0, stock=0):
        self.id = id
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    @classmethod
    def from_dict(cls, data):
        """Convert a dict (like from SQL fetch) into a Product object"""
        return cls(
            id=data.get("id"),
            name=data.get("name"),
            category=data.get("category"),
            price=data.get("price"),
            stock=data.get("stock")
        )

    def to_dict(self):
        """Convert the object back into a dictionary"""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "stock": self.stock
        }
