"""
crud/update.py

Generic UPDATE operations.
"""

from database.db_connection import get_connection


def update_record(table_name, id_column, record_id, data):
    """
    Updates any record.
    """

    connection = get_connection()

    cursor = connection.cursor()

    updates = ", ".join(
        [f"{column}=?" for column in data.keys()]
    )

    values = list(data.values())

    values.append(record_id)

    query = f"""
        UPDATE {table_name}
        SET {updates}
        WHERE {id_column}=?
    """

    cursor.execute(query, values)

    connection.commit()

    connection.close()