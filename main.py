# Inventory & Shop Management System
# Neil C. & Peter A.
product_name = []
product_price = []
product_stock = []

def addproduct(list_name, list_price, list_stock):
    product_quantity = int(input("How many products: "))
    for _  in range(product_quantity):
        input_name = input("Product name: ")
        input_price = int(input("Product price: "))
        input_stock = int(input("Product stock: "))
        list_name.append(input_name)
        list_price.append(input_price)
        list_stock.append(input_stock)
    print(f"{product_quantity} succesfully added!")

    return list_name, list_price, list_stock


def main() -> None:
    print("========== SHOP MANAGEMENT ==========")

    print("1. View Inventory")
    print("2. Add Product")
    print("3. Restock Product")
    print("4. Remove Product")
    print("5. Search Product")
    print("6. Purchase Product")
    print("7. Shop Statistics")
    print("8. Exit")
    input_choice =  int(input("Choose an option: "))

main()
