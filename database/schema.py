import sqlite3
#connect to the database
conn = sqlite3.connect('data/store.db')
#create a cursor object to execute SQL commands
cursor = conn.cursor()
#check if the products table exists, if not create it
context = conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='products';")
#create the products table if it does not exist
#product table schema: id, name, barcode, unit_type, price, quantity, category
if not context.fetchone():
    cursor.execute('''CREATE TABLE products (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        barcode TEXT NOT NULL,
                        unit_type TEXT NOT NULL,
                        price INTEGER NOT NULL,
                        quantity INTEGER NOT NULL,
                        category TEXT NOT NULL
                    )''')



conn.close()