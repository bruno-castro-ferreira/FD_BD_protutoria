
import mysql.connector

CONFIG = {
    'host': 'localhost',
    'database': 'protutoria',
    'user': 'root', 
    'password': '' 
}

conn = None 

try:
    conn = mysql.connector.connect(**CONFIG)
    print("--- Conexão OK. ---")
except mysql.connector.Error as err:
   
    print(f"\nERRO FATAL DE CONEXÃO: {err}")
    print("Verifique se o MySQL Server está ativo e as credenciais (user/password/database) estão corretas.")
    conn = None 