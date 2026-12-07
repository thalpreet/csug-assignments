"""Online Shopping Cart - Final Portfolio Project

Classes:
    ItemToPurchase - one product (name, price, quantity, description)
    ShoppingCart   - a customer's cart (customer_name, current_date, cart_items)

Run the file and use the menu to add, remove, change, and display items.
"""


class ItemToPurchase:
    def __init__(self, name="none", price=0.0, quantity=0, description="none"):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.description = description

    def print_item_cost(self):
        """Print 'name quantity @ $price = $total'."""
        total = self.price * self.quantity
        print(f"{self.name} {self.quantity} @ ${self.price:.2f} = ${total:.2f}")

    def get_cost(self):
        return self.price * self.quantity


class ShoppingCart:
    def __init__(self, customer_name="none", current_date="January 1, 2020"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []

    def add_item(self, item):
        """Add an ItemToPurchase object to the cart."""
        self.cart_items.append(item)

    def remove_item(self, item_name):
        """Remove the first item whose name matches item_name."""
        for item in self.cart_items:
            if item.name.lower() == item_name.lower():
                self.cart_items.remove(item)
                return
        print("Item not found in cart. Nothing removed.")

    def modify_item(self, item_to_modify):
        """Update the quantity of the cart item matching item_to_modify.name.

        item_to_modify is a temporary ItemToPurchase object holding the new
        quantity. Default values ("none" / 0.0 / 0) are not applied.
        """
        for item in self.cart_items:
            if item.name.lower() == item_to_modify.name.lower():
                if item_to_modify.quantity != 0:
                    item.quantity = item_to_modify.quantity
                if item_to_modify.price != 0.0:
                    item.price = item_to_modify.price
                if item_to_modify.description != "none":
                    item.description = item_to_modify.description
                return
        print("Item not found in cart. Nothing modified.")

    def get_num_items_in_cart(self):
        """Return the total quantity of all items in the cart."""
        return sum(item.quantity for item in self.cart_items)

    # Alias so either spelling of the method name works.
    get_num_items = get_num_items_in_cart

    def get_cost_of_cart(self):
        """Return the total cost of all items in the cart."""
        return sum(item.get_cost() for item in self.cart_items)

    def print_total(self):
        """Output the shopping cart with item costs and the cart total."""
        print(f"\nOUR SHOPPING CART - {self.customer_name}'s Shopping Cart - {self.current_date}")
        print(f"Number of Items: {self.get_num_items_in_cart()}")
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        else:
            for item in self.cart_items:
                item.print_item_cost()
        print(f"Total: ${self.get_cost_of_cart():.2f}")

    def print_descriptions(self):
        """Output each item's description."""
        print(f"\nOUR SHOPPING CART - {self.customer_name}'s Shopping Cart - {self.current_date}")
        print("Item Descriptions")
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        for item in self.cart_items:
            print(f"{item.name}: {item.description}")


def read_number(prompt, cast, minimum):
    """Keep asking until the user enters a valid number >= minimum."""
    while True:
        try:
            value = cast(input(prompt))
            if value < minimum:
                print(f"Please enter a value of at least {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def print_menu(cart):
    """Run the interactive menu until the user quits with 'q'."""
    menu = (
        "\nMENU\n"
        "a - Add item to cart\n"
        "r - Remove item from cart\n"
        "c - Change item quantity\n"
        "i - Output items' descriptions\n"
        "o - Output shopping cart\n"
        "q - Quit"
    )

    choice = ""
    while choice != "q":
        print(menu)
        choice = input("\nChoose an option: ").strip().lower()

        if choice == "a":
            print("\nADD ITEM TO CART")
            name = input("Enter the item name: ").strip()
            description = input("Enter the item description: ").strip()
            price = read_number("Enter the item price: ", float, 0.0)
            quantity = read_number("Enter the item quantity: ", int, 1)
            cart.add_item(ItemToPurchase(name, price, quantity, description))

        elif choice == "r":
            print("\nREMOVE ITEM FROM CART")
            name = input("Enter name of item to remove: ").strip()
            cart.remove_item(name)

        elif choice == "c":
            print("\nCHANGE ITEM QUANTITY")
            name = input("Enter the item name: ").strip()
            quantity = read_number("Enter the new quantity: ", int, 1)
            cart.modify_item(ItemToPurchase(name, quantity=quantity))

        elif choice == "i":
            cart.print_descriptions()

        elif choice == "o":
            cart.print_total()

        elif choice == "q":
            print("Goodbye!")

        else:
            print("Invalid option. Please choose a, r, c, i, o, or q.")


def main():
    customer_name = input("Enter customer's name: ").strip()
    current_date = input("Enter today's date (e.g., December 6, 2026): ").strip()
    print(f"\nCustomer name: {customer_name}")
    print(f"Today's date: {current_date}")

    cart = ShoppingCart(customer_name, current_date)
    print_menu(cart)


if __name__ == "__main__":
    main()
