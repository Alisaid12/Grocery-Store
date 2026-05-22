import mysql.connector

__cnx = None


def get_sql_connection():
    global __cnx

    if __cnx is None:
        __cnx = mysql.connector.connect(
            user="root",
            password="",
            host="127.0.0.1",
            port="3306",
            database = "grocery store"
        )
    return __cnx
