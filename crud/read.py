"""
crud/read.py

Generic SELECT operations with native dict-like row support.
"""

import sqlite3
from database.db_connection import get_connection


def _get_dict_connection():
    """Helper to ensure all cursor rows return dict-like objects."""
    conn = get_connection()
    conn.row_factory = sqlite3.Row  # 👈 Enables dict(row) and column indexing!
    return conn


def get_all(table_name):
    """
    Returns all rows in a table as a list of sqlite3.Row objects.
    """
    conn = _get_dict_connection()
    cursor = conn.cursor()

    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()

    conn.close()
    return rows if rows else []


def get_by_id(table_name, id_column, record_id):
    """
    Returns ONE single record matching the primary key (or None).
    Use this for searching specific entities by ID.
    """
    conn = _get_dict_connection()
    cursor = conn.cursor()

    cursor.execute(
        f"SELECT * FROM {table_name} WHERE {id_column}=?",
        (record_id,)
    )
    row = cursor.fetchone()

    conn.close()
    return row  # Returns a single sqlite3.Row or None


def get_all_by_field(table_name, field_column, field_value):
    """
    Returns ALL records matching a foreign key/field as a list.
    Use this when fetching skills or allocations for a project!
    """
    conn = _get_dict_connection()
    cursor = conn.cursor()

    cursor.execute(
        f"SELECT * FROM {table_name} WHERE {field_column}=?",
        (field_value,)
    )
    rows = cursor.fetchall()

    conn.close()
    return rows if rows else []