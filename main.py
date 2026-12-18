
products = [
    {"id": 1, "name": "Laptop", "price": 45000},
    {"id": 2, "name": "Smartphone", "price": 20000},
    {"id": 3, "name": "Headphones", "price": 1500},
    {"id": 4, "name": "Keyboard", "price": 800},
    {"id": 5, "name": "Mouse", "price": 500}
]


def display_products():
    print("\n--- E-Commerce Product Catalogue ---")

    for product in products:
        print("\nProduct ID:", product["id"])
        print("Name:", product["name"])
        print("Price: Rs.", product["price"])


def search_product():
    name = input("\nEnter product name to search: ")

    for product in products:
        if product["name"].lower() == name.lower():
            print("\nProduct Found!")
            print("Name:", product["name"])
            print("Price: Rs.", product["price"])
            return

    print("Product not found!")


def main():
    while True:
        print("\n1. Display Products")
        print("2. Search Product")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_products()

        elif choice == "2":
            search_product()

        elif choice == "3":
            print("Thank you for visiting!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
