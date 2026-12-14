# Calculate the purchase price of the product
def purchase_price(stock, price):

    purchase_price = stock * price

    return purchase_price

# Calculate the sale price of the product
def sale_price(stock, purchase_price, revenue):

    sale_price = stock * purchase_price * (1 + revenue / 100)

    return sale_price

# Calculate the inventory total value of the product
def total_inventory_value(stock, purchase_price):

    inventory_total_value = stock * purchase_price

    return inventory_total_value