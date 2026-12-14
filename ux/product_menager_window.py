import customtkinter as ctk
from services import services_product
#Create a window to menager the products in the store
def show_product():
    #window configuration
    window = ctk.CTk()
    window.title("Gerenciamento de Produtos")
    window.geometry("1280x720") 
    #container configuration
    container = ctk.CTkFrame(window)
    container.pack(pady=20, padx=60, fill="both", expand=True)
    #headers of the table
    header = ["ID", "Nome",
              "Código de Barras","Tipo de Unidade",
                "Preço", "Quantidade", 
                "Categoria"]
    for column, text in enumerate(header):
        label = ctk.CTkLabel(container, text=text, font=("Arial", 16, "bold"))
        label.grid(row=0, column=column, padx=5, pady=5)
    products = services_product.get_all_products()
    for row, product in enumerate(products, start=1):
        for column, value in enumerate(product):
            label = ctk.CTkLabel(container, text=value, font=("Arial", 14))
            label.grid(row=row, column=column, padx=5, pady=5)
    window.mainloop()
show_product()