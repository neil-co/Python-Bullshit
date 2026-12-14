# Inventory & Shop Management System
# Neil C. & Peter A.

def view_inventory(list_name, list_price, list_stock):
    print("====== INVENTORY ======\n")

    product_quantity = len(list_name)

    for i in range(product_quantity):
        print(f"{list_name[i]} ${list_price[i]} Stock: {list_stock[i]}")

    print(f"Total Products: {product_quantity}\n")

    return


def add_product(list_name, list_price, list_stock):
    product_quantity = int(input("How many products: "))

    for _  in range(product_quantity):
        input_name = input("Product name: ")
        input_price = int(input("Product price: "))
        input_stock = int(input("Product stock: "))

        print("\n")

        list_name.append(input_name)
        list_price.append(input_price)
        list_stock.append(input_stock)

    print(f"{product_quantity} succesfully added!")

    return


def remove_product(list_name, list_price, list_stock):
    product_name = input("Name of product to remove: ")

    product_quantity = len(list_name)

    for i in range(product_quantity):
        if product_name == list_name[i]:
            list_name.pop(i)
            list_price.pop(i)
            list_stock.pop(i)

            print(f"Removed {product_name} from inventory.\n")
       

    return


def search_product(list_name, list_price, list_stock):
    product_name = input("\nName of product to search: ")

    print("\n")

    product_quantity = len(list_name)

    for i in range(product_quantity):
        if product_name == list_name[i]:
            print(f"Product name: {product_name}")
            print(f"Product price: {list_price[i]}")
            print(f"Available stock: {list_stock[i]}\n")

            return

    print("\nProduct not found.\n")

    return

def restock_product(list_name, list_price, list_stock):
    product = input("Enter product name: ")

    product_quantity = len(list_name)

    for i in range(product_quantity):
        if product == list_name[i]:
            quantity = int(input("How many items would you like restock? "))

            if quantity <= 0:
                print("Invalid quantity.")
            else:
                list_stock[i] += quantity

                print("\n Restock succesful!")
                print(f"Product: {list_name[i]}")
                print(f"Added stock: {quantity}")
                print(f"Remaining Stock: {list_stock[i]}\n")
            break
        else:
            print("Product not found!\n")
        return


def purchase_product(list_name, list_price, list_stock):
    product = input("Enter product name: ")

    product_quantity = len(list_name)

    for i in range(product_quantity):
        if product == list_name[i]:

            quantity = int(input("How many would you like to purchase? "))

            if quantity <= 0:
                print("Invalid purchase quantity.")
            elif quantity <= list_stock[i]:
                total_cost = list_price[i] * quantity

                list_stock[i] -= quantity

                print("\n Purchase succesful!")
                print(f"Product: {list_name[i]}")
                print(f"Quantity: {quantity}")
                print(f"Total Cost: ${total_cost}")
                print(f"Remaining Stock: {list_stock[i]}\n")
            else:
                print("Not enough stock available!")
            break
        else:
            print("Product not found! \n")

    return



def main() -> None:
    product_name = []
    product_price = []
    product_stock = []
    
    print("**Inventory Management System**\n")

    print("Adding products")

    add_product(product_name, product_price, product_stock)

    while True:


        print("========== SHOP MANAGEMENT ==========")

        print("1. View Inventory")
        print("2. Add Product")
        print("3. Restock Product")
        print("4. Remove Product")
        print("5. Search Product")
        print("6. Purchase Product")
        print("7. Shop Statistics")
        print("8. Exit")
        
        print("\n")

        input_choice = int(input("Choose an option: "))

        if input_choice == 1:
            view_inventory(product_name, product_price, product_stock)

        elif input_choice == 2:
            add_product(product_name, product_price, product_stock)

        elif input_choice == 5:
            search_product(product_name, product_price, product_stock)

        elif input_choice == 4:
            remove_product(product_name, product_price, product_stock)

        elif input_choice == 6:
            purchase_product(product_name, product_price, product_stock)

        elif input_choice == 8:
            print("Bye.")
            break


main()
