import pymysql

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="api",
        password="123",
        database="taller",
        cursorclass=pymysql.cursors.DictCursor
    )
