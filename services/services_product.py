from models.product import Product
from database.schema import create_product
# variable to hold the product object and the list of products
product  = Product()
#Function to create the product object
def create_product(name, barcode, unit_type, price, quantity):
    product.set_product(name, barcode, unit_type, price, quantity)
def search_product_by_barcode(barcode):
    #search for the product in the database by barcode
    pass
def update_product(product_id, name, barcode, unit_type, price, quantity):
    #update the product in the database
    pass
def delete_product(product_id):
    #delete the product from the database
    pass
