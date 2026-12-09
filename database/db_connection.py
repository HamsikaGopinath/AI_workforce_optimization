"""
Database Connection Module
"""

import sqlite3
from config import DATABASE_PATH


def get_connection():
    """
    Returns SQLite database connection.
    """

    connection = sqlite3.connect(DATABASE_PATH)

    connection.execute("PRAGMA foreign_keys = ON")

    connection.row_factory = sqlite3.Row

    return connection