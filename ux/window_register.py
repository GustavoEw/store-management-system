import customtkinter as ctk
from services.services_product import create_product
#Create a window to register a new product
window_register = ctk.CTk()
#title and size of the window
window_register.title("Registrar Produto")
window_register.geometry("1280x720")
# make the window resizable
window_register.resizable(True, True)
#create the entry fields for the product information
name_label = ctk.CTkLabel(window_register, text="Nome:")
name_label.pack()
name_entry = ctk.CTkEntry(window_register)
name_entry.pack(pady=10)
barcode_label = ctk.CTkLabel(window_register, text="Código de Barras:")
barcode_label.pack()
barcode_entry = ctk.CTkEntry(window_register)
barcode_entry.pack(pady=10)
unit_type_select =ctk.CTkOptionMenu(window_register, values=["Unidade", "Gramas"])
unit_type_select.pack(pady=10)
price_label = ctk.CTkLabel(window_register, text="Preço:")
price_label.pack()
price_entry = ctk.CTkEntry(window_register)
price_entry.pack(pady=10)
quantity_label = ctk.CTkLabel(window_register, text="Quantidade:")
quantity_label.pack()
quantity_entry = ctk.CTkEntry(window_register)
quantity_entry.pack(pady=10)

create_button = ctk.CTkButton(window_register, text="Registrar Produto", command= lambda: create_product(name_entry.get(), barcode_entry.get(), unit_type_select.get(), price_entry.get(), quantity_entry.get()))
create_button.pack(pady=20)
create_button.configure(width=200, height=50)   
window_register.mainloop()