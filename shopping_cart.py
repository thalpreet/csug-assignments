class ItemToPurchase:
    """Represents one item in the online shopping cart."""

    def __init__(self, item_name="none", item_price=0.0, item_quantity=0):
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity

    def print_item_cost(self):
        total = self.item_price * self.item_quantity
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price} = ${total}")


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


def main():
    SENTINEL = "quit"
    cart = []

    print(f"Enter items for your cart. Type '{SENTINEL}' as the item name to finish.\n")

    while True:
        name = input("Enter the item name (or 'quit' to finish): ").strip()
        if name.lower() == SENTINEL:
            break
        if not name:
            print("Item name cannot be empty.")
            continue

        price = read_number(f"Enter the price of {name}: ", float)
        quantity = read_number(f"Enter the quantity of {name}: ", int)

        cart.append(ItemToPurchase(name, price, quantity))
        print(f"Added {name} to the cart.\n")

    print("\nTOTAL COST")
    if not cart:
        print("Your cart is empty.")
        print("Total: $0.0")
        return

    total_cost = 0.0
    for item in cart:
        item.print_item_cost()
        total_cost += item.item_price * item.item_quantity

    print(f"Total: ${total_cost}")


if __name__ == "__main__":
    main()
