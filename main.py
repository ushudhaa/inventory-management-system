FILE_PATH = "products.txt"

def read_products():
    products = []
    try:
        with open(FILE_PATH, "r") as file:
            for line in file:
                parts = line.strip().split(", ")
                if len(parts) == 5:
                    try:
                        product = {
                            "name": parts[0],
                            "brand": parts[1],
                            "stock": int(parts[2]),
                            "cost_price": float(parts[3]),
                            "country": parts[4],
                            "sell_price": float(parts[3]) * 2  # 200% markup
                        }
                        products.append(product)
                    except ValueError:
                        print(f"Skipping invalid product entry: {line}")
    except FileNotFoundError:
        print("The file was not found.")
    return products

def write_products(products):
    with open(FILE_PATH, "w") as file:
        for p in products:
            file.write(f"{p['name']}, {p['brand']}, {p['stock']}, {p['cost_price']}, {p['country']}\n")

def display_products(products):
    print("\n--- Product List ---")
    if not products:
        print("No products found.")
    for p in products:
        print(f"{p['name']} ({p['brand']}) - Stock: {p['stock']} | Cost: Rs.{p['cost_price']} | Sell: Rs.{p['sell_price']} | Country: {p['country']}")

def add_product():
    print("\n--- Add New Product ---")
    name = input("Enter product name: ")
    brand = input("Enter brand: ")
    try:
        stock = int(input("Enter stock quantity: "))
        cost_price = float(input("Enter cost price (Rs.): "))
    except ValueError:
        print("Invalid input for stock or price. Try again.")
        return
    country = input("Enter country of origin: ")
    
    with open(FILE_PATH, "a") as file:
        file.write(f"{name}, {brand}, {stock}, {cost_price}, {country}\n")
    print("Product added successfully!")

def add_product_stock():
    print("\n--- Add Stock to Existing Product ---")
    name = input("Enter the product name: ").strip().lower()
    products = read_products()
    found = False

    for p in products:
        if p["name"].lower() == name:
            try:
                additional_stock = int(input(f"Enter quantity to add to '{p['name']}' (current stock: {p['stock']}): "))
                p["stock"] += additional_stock
                found = True
                break
            except ValueError:
                print("Invalid stock input.")
                return
    
    if found:
        write_products(products)
        print("Stock updated successfully.")
    else:
        print("Product not found.")

def main_func():
    while True:
        print("\nChoose an option:")
        print("1. Display products")
        print("2. Add new product")
        print("3. Add stock to existing product")
        print("4. Exit")
        choice = input("Enter your choice (1/2/3/4): ")

        if choice == "1":
            products = read_products()
            display_products(products)
        elif choice == "2":
            add_product()
        elif choice == "3":
            add_product_stock()
        elif choice == "4":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main_func()
