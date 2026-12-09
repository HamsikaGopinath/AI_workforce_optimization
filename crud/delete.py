"""
crud/delete.py

Generic DELETE operations.
"""

from database.db_connection import get_connection


def delete_record(table_name, id_column, record_id):
    """
    Deletes one record.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        f"""
        DELETE FROM {table_name}
        WHERE {id_column}=?
        """,
        (record_id,)
    )

    connection.commit()

    connection.close()