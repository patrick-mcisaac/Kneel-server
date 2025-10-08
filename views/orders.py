"""
functions to handle orders

ONCE COMPLETE TRY TO REFACTOR TO A CLASS WITH METHODS
"""

import sqlite3
import json


class Orders:

    def get_all_orders(url):
        """get list of all orders from db"""
        with sqlite3.connect("./kneeldiamonds.sqlite3") as conn:
            # set row factory to return as tuple and dictionary
            conn.row_factory = sqlite3.Row

            db_cursor = conn.cursor()
            # write sql to get the orders
            # refactor so this is a fetch with expand

            if "_expand" in url["query_params"]:

                db_cursor.execute(
                    """
                                SELECT
                                    o.id orderId,
                                    o.timestamp,
                                    o.metal_id,
                                    o.style_id,
                                    o.size_id,
                                    st.id styleId,
                                    st.style,
                                    st.price stylePrice,
                                    m.id metalId,
                                    m.metal,
                                    m.price metalPrice,
                                    si.id sizeId,
                                    si.carets,
                                    si.price sizePrice
                                FROM Orders o
                                JOIN Styles st
                                ON st.id = o.style_id
                                JOIN Metals m
                                ON m.id = o.metal_id
                                JOIN Sizes si
                                ON si.id = o.size_id
                                """
                )

                rows = db_cursor.fetchall()
                order_data = []
                for row in rows:

                    # create dicts for each table
                    metal = {
                        "id": row["metalId"],
                        "metal": row["metal"],
                        "price": row["metalPrice"],
                    }

                    size = {
                        "id": row["sizeId"],
                        "carets": row["carets"],
                        "price": row["sizePrice"],
                    }

                    style = {
                        "id": row["styleId"],
                        "style": row["style"],
                        "price": row["stylePrice"],
                    }
                    order = {
                        "id": row["orderId"],
                        "timestamp": row["timestamp"],
                        "metalId": row["metal_id"],
                        "sizeId": row["size_id"],
                        "styleId": row["style_id"],
                        "metal": metal,
                        "size": size,
                        "style": style,
                    }

                    order_data.append(order)
            else:
                db_cursor.execute(""" SELECT * FROM Orders """)
                rows = db_cursor.fetchall()

                order_data = []
                for row in rows:
                    order = {
                        "id": row["id"],
                        "timestamp": row["timestamp"],
                        "metalId": row["metal_id"],
                        "sizeId": row["size_id"],
                        "styleId": row["style_id"],
                    }
                    order_data.append(order)

            serialized_orders = json.dumps(order_data)

            return serialized_orders

    def get_single_order(pk):
        """get a single order"""
        with sqlite3.connect("./kneeldiamonds.sqlite3") as conn:
            conn.row_factory = sqlite3.Row
            db_cursor = conn.cursor()
            # refactor so this is a fetch with expand
            db_cursor.execute(
                """
                            SELECT
                                o.id orderId,
                                st.id styleId,
                                st.style,
                                st.price stylePrice,
                                m.id metalId,
                                m.metal,
                                m.price metalPrice,
                                si.id sizeId,
                                si.carets,
                                si.price sizePrice
                            FROM Orders o
                            JOIN Styles st
                            ON st.id = o.style_id
                            JOIN Metals m
                            ON m.id = o.metal_id
                            JOIN Sizes si
                            ON si.id = o.size_id
                            WHERE o.id == ? """,
                (pk,),
            )

            order_data = db_cursor.fetchone()
            metal = {
                "id": order_data["metalId"],
                "metal": order_data["metal"],
                "price": order_data["metalPrice"],
            }

            size = {
                "id": order_data["sizeId"],
                "carets": order_data["carets"],
                "price": order_data["sizePrice"],
            }

            style = {
                "id": order_data["styleId"],
                "style": order_data["style"],
                "price": order_data["stylePrice"],
            }

            order = {
                "id": order_data["orderId"],
                "metal": metal,
                "size": size,
                "style": style,
            }

            serialized_orders = json.dumps(order)

        return serialized_orders

    def create_order(order_data):
        """add a new order"""

        with sqlite3.connect("./kneeldiamonds.sqlite3") as conn:
            db_cursor = conn.cursor()
            db_cursor.execute(
                """
                INSERT INTO Orders (metal_id, size_id, style_id)
                VALUES(?,?,?)
                """,
                (order_data["metal_id"], order_data["size_id"], order_data["style_id"]),
            )

            rows_added = db_cursor.rowcount

        return True if rows_added > 0 else False

    def delete_order(pk):
        """delete an order"""

        with sqlite3.connect("./kneeldiamonds.sqlite3") as conn:
            db_cursor = conn.cursor()

            db_cursor.execute(
                """ DELETE FROM Orders
                            Where id = ?  """,
                (pk,),
            )

            rows_deleted = db_cursor.rowcount

        return True if rows_deleted > 0 else False
