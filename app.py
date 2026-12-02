currency = "UZS"

products = {
    "Telefon": 2000000,
    "Noutbuk": 5000000,
    "Quloqchin": 150000
}

print("Onlayn do'kon")
def show_catalog():
    for name, price in products.items():
        print(f"{name}: {price} {currency}")

show_catalog()
cart = []

def add_to_cart(name):
    cart.append(name)
    print(f"Savatga qo'shildi: {name}")

add_to_cart("Telefon")
def create_order():
    total = sum(products[name] for name in cart)
    print(f"Buyurtma summasi: {total} {currency}")

create_order()
