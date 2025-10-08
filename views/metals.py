"""handle metals sql queries"""

import sqlite3
import json


class Metals:

    def update_metal(pk, body):
        """Update Metal"""
        with sqlite3.connect("./kneeldiamonds.sqlite3") as conn:
            db_cursor = conn.cursor()
            db_cursor.execute(
                """
                            UPDATE Metals
                                SET
                                    id = ?,
                                    metal = ?,
                                    price = ?
                            WHERE id = ?
                            """,
                (body["id"], body["metal"], body["price"], pk),
            )

            row_affected = db_cursor.rowcount
        return True if row_affected > 0 else False
