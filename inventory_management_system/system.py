# Import the product information, supplier information and the calculates for calculate the purchase total price, sale total price and inventory total value
from product import Product
from supplier import Supplier
from financial_calculate import purchase_price, sale_price, total_inventory_value

# Enter the product data
name = input("Ingrese el Nombre del Producto: ")
description = input("Ingrese la Descripcion del Producto: ")
category = input("Ingrese la Categoria del Producto: ")
stock = int(input("Ingrese el Stock del Producto: "))
price = int(input("Ingrese el Precio del Producto: "))
revenue = float(input("Ingrese las Ganancias obtenidas del Producto: "))

# Enter the supplier data
supplier = input("Ingrese el Nombre del Proveedor: ")

# Call the object for enter product data
product_data = Product(name=name, description=description, category=category, stock=stock, price=price, revenue=revenue)

# Call the object for enter supplier data
supplier_data = Supplier(name=supplier)

# Call the function for calculate the purchase price
total_purchase_price_product = purchase_price(stock, price)

# Call the function for calculate the sale price
total_sale_price_product = sale_price(stock, total_purchase_price_product, revenue)

# Call the function for calculate the inventory total value of the product
total_inventory_value_product = total_inventory_value(stock, total_purchase_price_product)

# Display the product information
print("")
print("INFORMACION DEL PRODUCTO")
print(f"Nombre del Producto: {product_data.name}")
print(f"Descripcion del Producto: {product_data.description}")
print(f"Categoria del Producto: {product_data.category}")
print(f"Stock del Producto: {product_data.stock}")
print(f"Precio del Producto: ${product_data.price}")
print(f"Ganancias obtenidas del Producto: ${product_data.revenue}")
print("")

# Display the supplier information
print("INFORMACION DEL PROVEEDOR")
print(f"Nombre del Proveedor: {supplier_data.name}")
print("")

# Display the calculates of the purchase price, sale price and inventory total value
print("CALCULOS DE PRECIOS")
print(f"Precio Total de Compras del Producto: ${total_purchase_price_product}")
print(f"Precio Total de Ventas del Producto: ${total_sale_price_product}")
print(f"Valor Total de Inventario del Producto: ${total_inventory_value_product}")