import psycopg2
from psycopg2.extras import RealDictCursor
import os

class PostgresAPIKeyValidator:
    def __init__(self):
        self.conn_params = {
            "host": os.getenv("DB_HOST"),
            "database": os.getenv("DB_NAME"),
            "user": os.getenv("DB_USER"),
            "password": os.getenv("DB_PASSWORD"),
        }

    def validate(self, api_key: str):
        conn = psycopg2.connect(**self.conn_params, cursor_factory=RealDictCursor)
        cursor = conn.cursor()

        query = """
            SELECT id, name
            FROM companies
            WHERE api_key = %s
            LIMIT 1;
        """

        cursor.execute(query, (api_key,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result