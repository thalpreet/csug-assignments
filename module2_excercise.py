# Online Shopping Cart - Milestone 2
# Gathers item data from the user into lists (arrays) and performs basic arithmetic.

print("Online Shopping Cart - Item Entry")
print("-" * 35)

item_names = []
item_descriptions = []
item_prices = []
item_quantities = []

num_items = int(input("How many different items are you buying? "))

# --- Gather data ---
for i in range(num_items):
    print(f"\nItem {i + 1}")
    item_names.append(input("Enter the item name: "))
    item_descriptions.append(input("Enter the item description: "))
    item_prices.append(float(input("Enter the item price: ")))
    item_quantities.append(int(input("Enter the quantity: ")))

# --- Arithmetic ---
item_subtotals = []
for i in range(num_items):
    item_subtotals.append(item_prices[i] * item_quantities[i])

cart_subtotal = sum(item_subtotals)
tax_rate = 0.08
sales_tax = cart_subtotal * tax_rate
cart_total = cart_subtotal + sales_tax

# --- Output ---
print("\nOrder Summary")
print("-" * 35)
for i in range(num_items):
    print(f"{item_names[i]} ({item_descriptions[i]}): "
          f"{item_quantities[i]} @ ${item_prices[i]:.2f} = ${item_subtotals[i]:.2f}")
print(f"Subtotal: ${cart_subtotal:.2f}")
print(f"Sales tax (8%): ${sales_tax:.2f}")
print(f"Total: ${cart_total:.2f}")