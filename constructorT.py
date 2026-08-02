class Product:
    def __init__(self, product_name = "", product_price = 0, category = ""):
        self.product_name = product_name
        self.product_price = product_price
        self.category = category


product1 = Product("Mobile", 20000, "Electronics")
product1.product_price = 30000
print(product1.__dict__)