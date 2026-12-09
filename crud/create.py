"""
crud/create.py

Generic INSERT operations.
"""

from database.db_connection import get_connection


def insert_record(table_name, data):
    """
    Inserts a record into any table.

    Parameters
    ----------
    table_name : str
        Name of the table.

    data : dict
        Dictionary containing column names and values.

    Returns
    -------
    int
        ID of inserted row.
    """

    connection = get_connection()

    cursor = connection.cursor()

    columns = ", ".join(data.keys())

    placeholders = ", ".join(["?"] * len(data))

    query = f"""
        INSERT INTO {table_name}
        ({columns})
        VALUES
        ({placeholders})
    """

    cursor.execute(query, tuple(data.values()))

    connection.commit()

    row_id = cursor.lastrowid

    connection.close()

    return row_id