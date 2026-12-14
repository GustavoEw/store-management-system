from models.product import Product
# variable to hold the product object and the list of products
product  = Product()
#Function to create the product object
def create_product(name, barcode, unit_type, price, quantity):
    product.set_product(name, barcode, unit_type, price, quantity)
    product.set_product_in_database()
def search_product_by_barcode(barcode):
    #search for the product in the database by barcode
    pass
def update_product(product_id, name, barcode, unit_type, price, quantity):
    #update the product in the database
    pass
def delete_product(product_id):
    #delete the product from the database
    pass
def get_all_products():
    from database.schema import get_all_products_data
    products = get_all_products_data()
    for product in products:
        product_obj = Product()
        product_obj.id = product[0]
        product_obj.name = product[1]
        product_obj.barcode = product[2]
        product_obj.unit_type = product[3]
        product_obj.price = product[4]
        product_obj.quantity = product[5]
        yield (product_obj.id, 
               product_obj.name, 
               product_obj.barcode, 
               product_obj.unit_type, 
               f"R$ {product_obj.price/100:.2f}", 
               f"{product_obj.quantity/1000:.3f} kg" if product_obj.unit_type == "Gramas" else f"{product_obj.quantity} un", 
               "Categoria")
    return products