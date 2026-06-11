class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity


class Bill:
    def __init__(self):
        self.tax_rate = 0.10

    def calculate_total(self, product):
        subtotal = product.price * product.quantity
        tax = subtotal * self.tax_rate
        total = subtotal + tax
        return total


# Input for first product
name1 = input("Enter item name: ")
price1 = float(input("Enter item price: "))
quantity1 = int(input("Enter item quantity: "))
product1 = Product(name1, price1, quantity1)

# Input for second product
name2 = input("Enter item name: ")
price2 = float(input("Enter item price: "))
quantity2 = int(input("Enter item quantity: "))
product2 = Product(name2, price2, quantity2)

bill = Bill()

# Display bill in tabular format
print("\nBill:")
print("-" * 45)
print("Name\tPrice\tQuantity\tTotal")
print("-" * 45)
print(f"{product1.name}\t{product1.price}\t{product1.quantity}\t\t{bill.calculate_total(product1):.2f}")
print(f"{product2.name}\t{product2.price}\t{product2.quantity}\t\t{bill.calculate_total(product2):.2f}")
print("-" * 45)
