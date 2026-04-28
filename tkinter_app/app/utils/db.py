import pyodbc
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DatabaseHelper:
    def __init__(self):
        # Update these parameters based on your local SQL Server configuration
        self.server = 'localhost' # or your server name, e.g., 'localhost\\SQLEXPRESS'
        self.database = 'ems_db'
        # For Windows Authentication:
        self.connection_string = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={self.server};DATABASE={self.database};Trusted_Connection=yes;'
        
        # If using SQL Server Authentication, use this format instead:
        # self.username = 'sa'
        # self.password = 'your_password'
        # self.connection_string = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={self.server};DATABASE={self.database};UID={self.username};PWD={self.password};'

    def get_connection(self):
        try:
            conn = pyodbc.connect(self.connection_string)
            return conn
        except Exception as e:
            logger.error(f"Error connecting to database: {e}")
            return None

    def execute_query(self, query, params=None, fetch=False, fetch_one=False):
        conn = self.get_connection()
        if not conn:
            return None
        
        result = None
        try:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            if fetch:
                if fetch_one:
                    result = cursor.fetchone()
                else:
                    result = cursor.fetchall()
            else:
                conn.commit()
                result = True # indicating success
                
        except Exception as e:
            logger.error(f"Database error executing query: {query}. Error: {e}")
            result = None
        finally:
            if conn:
                conn.close()
                
        return result
