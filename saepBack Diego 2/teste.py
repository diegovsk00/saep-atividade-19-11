from utils.db import connection
from mysql.connector import Error

def teste():
    try:
        conn = connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("select * from usuario where email = 'diego@gmail.com'")
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        return user

    except Error as e:
        print(f"Erro ao buscar email {e}")

print(teste())