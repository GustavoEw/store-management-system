#representation of a product in the store
class Product:
    def __init__(self):
       self.id = None
       self.name = None
       self.barcode = None
       self.unit_type = None
       self.price = None
       self.quantity = None
       self.category = None
       self.active = True

    def set_product(self,  name, barcode, unit_type, price, quantity):
        self.name = name
        self.barcode = barcode
        self.unit_type = unit_type
        if isinstance(price, str):
            self.price = float(price)
        self.price = int(round(self.price.replace(',', '.'))*100)
        if isinstance(quantity, str):
            self.quantity = float(quantity)
        self.quantity = int(round(self.quantity.replace(',', '.'))*100)
    def get_product(self):
        return {
            "id": self.id,
            "name": self.name,
            "barcode": self.barcode,
            "unit_type": self.unit_type,
            "price": self.price,    
            "quantity": self.quantity,
            "category": self.category,
            "active": self.active
        }
    def deactivate(self):
        self.active = False
    def get_id(self):
        return self.id
    def set_product_in_database(self):
        from database.schema import set_data_product
        set_data_product(self.name, self.barcode, self.unit_type, self.price, self.quantity)