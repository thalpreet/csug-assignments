class ItemToPurchase:
    """Represents one item in the online shopping cart."""

    def __init__(self, item_name="none", item_price=0.0, item_quantity=0,
                 item_description="none"):
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity
        self.item_description = item_description

    def print_item_cost(self):
        total = self.item_price * self.item_quantity
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price:.2f} = ${total:.2f}")

    def print_item_description(self):
        print(f"{self.item_name}: {self.item_description}")


class ShoppingCart:
    """Manages a customer's collection of ItemToPurchase objects."""

    def __init__(self, customer_name="none", current_date="January 1, 2020"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []

    def add_item(self, item):
        self.cart_items.append(item)

    def remove_item(self, item_name):
        for item in self.cart_items:
            if item.item_name == item_name:
                self.cart_items.remove(item)
                return
        print("Item not found in cart. Nothing removed.")

    def modify_item(self, item):
        """Update a cart item using the non-default values of `item`."""
        for cart_item in self.cart_items:
            if cart_item.item_name == item.item_name:
                if item.item_description != "none":
                    cart_item.item_description = item.item_description
                if item.item_price != 0.0:
                    cart_item.item_price = item.item_price
                if item.item_quantity != 0:
                    cart_item.item_quantity = item.item_quantity
                return
        print("Item not found in cart. Nothing modified.")

    def get_num_items_in_cart(self):
        return sum(item.item_quantity for item in self.cart_items)

    def get_cost_of_cart(self):
        return sum(item.item_price * item.item_quantity for item in self.cart_items)

    def print_total(self):
        print(f"\n{self.customer_name}'s Shopping Cart - {self.current_date}")
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
            print(f"Total: ${0:.2f}")
            return
        print(f"Number of Items: {self.get_num_items_in_cart()}\n")
        for item in self.cart_items:
            item.print_item_cost()
        print(f"\nTotal: ${self.get_cost_of_cart():.2f}")

    def print_descriptions(self):
        print(f"\n{self.customer_name}'s Shopping Cart - {self.current_date}")
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
            return
        print("\nItem Descriptions")
        for item in self.cart_items:
            item.print_item_description()


def read_number(prompt, number_type):
    """Keep asking until the user enters a valid, non-negative number."""
    while True:
        try:
            value = number_type(input(prompt))
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please try again.")


def print_menu(cart):
    menu = (
        "\nMENU\n"
        "a - Add item to cart\n"
        "r - Remove item from cart\n"
        "c - Change item quantity\n"
        "i - Output items' descriptions\n"
        "o - Output shopping cart\n"
        "q - Quit"
    )

    while True:
        print(menu)
        choice = input("\nChoose an option: ").strip().lower()

        if choice == "a":
            print("\nADD ITEM TO CART")
            name = input("Enter the item name: ").strip()
            if not name:
                print("Item name cannot be empty.")
                continue
            description = input("Enter the item description: ").strip() or "none"
            price = read_number("Enter the item price: ", float)
            quantity = read_number("Enter the item quantity: ", int)
            cart.add_item(ItemToPurchase(name, price, quantity, description))
            print(f"Added {name} to the cart.")

        elif choice == "r":
            print("\nREMOVE ITEM FROM CART")
            name = input("Enter name of item to remove: ").strip()
            cart.remove_item(name)

        elif choice == "c":
            print("\nCHANGE ITEM QUANTITY")
            name = input("Enter the item name: ").strip()
            quantity = read_number("Enter the new quantity: ", int)
            cart.modify_item(ItemToPurchase(name, 0.0, quantity))

        elif choice == "i":
            cart.print_descriptions()

        elif choice == "o":
            cart.print_total()

        elif choice == "q":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose a, r, c, i, o, or q.")


def main():
    customer_name = input("Enter customer's name: ").strip() or "none"
    current_date = input("Enter today's date (e.g., November 20, 2026): ").strip() \
        or "January 1, 2020"
    print(f"\nCustomer name: {customer_name}")
    print(f"Today's date: {current_date}")

    cart = ShoppingCart(customer_name, current_date)
    print_menu(cart)


if __name__ == "__main__":
    main()
