import pyodbc

class Database:
    def __init__(self):
        # Connection details for SQL Server
        self.connection_string = (
            "Driver={ODBC Driver 17 for SQL Server};"
            "Server=DESKTOP-T5URVUA;"       # ✅ Replace if your SQL Server name differs
            "Database=billing_db;"          # ✅ Database name
            "Trusted_Connection=yes;"
            "TrustServerCertificate=yes;"
        )
        self.connection = None
        self.cursor = None

    def connect(self):
        """Establish connection to SQL Server"""
        try:
            self.connection = pyodbc.connect(self.connection_string)
            self.cursor = self.connection.cursor()
            print("✅ Connected to SQL Server successfully.")
        except Exception as e:
            print(f"❌ Database connection failed: {e}")

    def execute_query(self, query, params=None):
        """Execute INSERT, UPDATE, DELETE statements"""
        try:
            if not self.cursor:
                self.connect()
            self.cursor.execute(query, params or [])
            self.connection.commit()
        except Exception as e:
            print(f"❌ Query execution failed: {e}")

    def fetch_all(self, query, params=None):
        """Execute SELECT query and return all rows as list of dicts"""
        try:
            if not self.cursor:
                self.connect()
            self.cursor.execute(query, params or [])
            columns = [column[0] for column in self.cursor.description]
            return [dict(zip(columns, row)) for row in self.cursor.fetchall()]
        except Exception as e:
            print(f"❌ Fetch failed: {e}")
            return []

    def fetch_one(self, query, params=None):
        """Execute SELECT query and return a single row as dict"""
        try:
            if not self.cursor:
                self.connect()
            self.cursor.execute(query, params or [])
            row = self.cursor.fetchone()
            if not row:
                return None
            columns = [column[0] for column in self.cursor.description]
            return dict(zip(columns, row))
        except Exception as e:
            print(f"❌ Fetch one failed: {e}")
            return None

    def close(self):
        """Close database connection"""
        try:
            if self.cursor:
                self.cursor.close()
            if self.connection:
                self.connection.close()
            print("🔌 Database connection closed.")
        except Exception as e:
            print(f"⚠️ Error closing connection: {e}")
