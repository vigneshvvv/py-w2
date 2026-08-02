class dimensions:
    def __init__(self, width, height):
        self.width = width
        self.height = height

class Product:
    def __init__(self, productName, category, tags, width, height):
        self.productName = productName
        self.category = category
        self.tags = tags
        self.dimensions = dimensions(width, height)


tag = ["fragrances", "perfumes"]

product = Product("perfume", "fragrance", tag, 29.36, 27.27)
print(product.tags[0])

products = list()

product2 = Product("Mobile", "Electronics", tag, 29.36, 27.27)
product3 = Product("Laptop", "fragrance", tag, 29.36, 27.27)

products.append(product)
products.append(product2)
products.append(product3)

for p in products:
    print(p.__dict__)

productsN = [
    Product("perfume", "fragrance", tag, 29.36, 27.27),
    Product("Mobile", "Electronics", tag, 29.36, 27.27)
]


