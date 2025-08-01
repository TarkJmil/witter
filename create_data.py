from tkinter import ttk,messagebox
import mysql.connector




def create_data():
    con = mysql.connector.connect(
        host = 'localhost',
        user = 'root',
        password = ''
    )
    cur = con.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS employee_database")
    
    cur.execute("USE employee_database")
    cur.execute("""
                CREATE TABLE IF NOT EXISTS employee(
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100),
                    gender VARCHAR(10),
                    age INT ,
                    address VARCHAR(250),
                    contact VARCHAR(15)
                )
    """)
    con.commit()
    con.close()    
create_data()
