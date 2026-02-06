FILE_PATH = "products.txt"
def read_products():
    products = []
    try:
        with open(FILE_PATH, "r") as file:
            for line in file:
                parts = line.strip().split(", ")
                if len(parts) == 5:
                    product = {
                        "name": parts[0],
                        "brand": parts[1],
                        "stock": int(parts[2]),
                        "cost_price": float(parts[3]),
                        "country": parts[4],
                        "sell_price": float(parts[3]) * 2  # 200% markup
                    }
                    products.append(product)
    except FileNotFoundError:
        print("The file was not found.")
    return products

def display_products(products):
    print("\n--- Product List ---")
    for p in products:
        print(f"{p['name']} ({p['brand']}) - Stock: {p['stock']} | Cost: Rs.{p['cost_price']} | Sell: Rs.{p['sell_price']} | Country: {p['country']}")

if __name__ == "__main__":
    products = read_products()
    display_products(products)
