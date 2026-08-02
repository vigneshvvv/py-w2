class Product:
    product_name = ""
    product_price = 0
    category = ""

product1 = Product()
product1.product_name = "Mobile"
product1.product_price = 30000
product1.category = "Electronics"


product2 = Product()
product2.product_name = "Laptop"
product2.product_price = 50000
product2.category = "Electronics"

print(product1.__dict__)
print(product2.__dict__)