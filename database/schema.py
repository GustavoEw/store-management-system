import sqlite3
from unicodedata import name
#connect to the database
conn = sqlite3.connect('data/store.db')
#enable foreign key support
conn.execute("PRAGMA foreign_keys = 1")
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
                        barcode TEXT ,
                        unit_type TEXT NOT NULL,
                        price INTEGER NOT NULL,
                        quantity INTEGER NOT NULL
                    )''')
#function to insert a new product into the products table
def set_data_product(name, barcode, unit_type, price, quantity):
    print("Inserting product into database:", name, barcode, unit_type, price, quantity)

    cursor.execute(
        "INSERT INTO products (name, barcode, unit_type, price, quantity) VALUES (?, ?, ?, ?, ?)",
        (name, barcode, unit_type, price, quantity)
    )

    conn.commit()
    conn.close()
def get_all_products_data():
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    return products