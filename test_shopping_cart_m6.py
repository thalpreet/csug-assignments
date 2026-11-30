import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from shopping_cart_m6 import (
    ItemToPurchase,
    ShoppingCart,
    read_number,
)


class ItemToPurchaseTestCase(unittest.TestCase):
    def test_defaults(self):
        item = ItemToPurchase()
        self.assertEqual(item.item_name, "none")
        self.assertEqual(item.item_price, 0.0)
        self.assertEqual(item.item_quantity, 0)
        self.assertEqual(item.item_description, "none")

    def test_custom_values(self):
        item = ItemToPurchase("Coffee", 8.5, 3, "Dark roast")
        self.assertEqual(item.item_name, "Coffee")
        self.assertEqual(item.item_price, 8.5)
        self.assertEqual(item.item_quantity, 3)
        self.assertEqual(item.item_description, "Dark roast")

    def test_print_item_cost(self):
        item = ItemToPurchase("Coffee", 8.5, 3)
        output = StringIO()
        with redirect_stdout(output):
            item.print_item_cost()
        self.assertEqual(output.getvalue(), "Coffee 3 @ $8.50 = $25.50\n")

    def test_print_item_description(self):
        item = ItemToPurchase("Coffee", 8.5, 1, "Dark roast")
        output = StringIO()
        with redirect_stdout(output):
            item.print_item_description()
        self.assertEqual(output.getvalue(), "Coffee: Dark roast\n")


class ShoppingCartTestCase(unittest.TestCase):
    def setUp(self):
        self.cart = ShoppingCart("John Doe", "November 23, 2026")
        self.coffee = ItemToPurchase("Coffee", 8.5, 2, "Dark roast")
        self.bagel = ItemToPurchase("Bagel", 3.25, 4, "Whole wheat")

    def test_defaults(self):
        cart = ShoppingCart()
        self.assertEqual(cart.customer_name, "none")
        self.assertEqual(cart.current_date, "January 1, 2020")
        self.assertEqual(cart.cart_items, [])

    def test_add_item(self):
        self.cart.add_item(self.coffee)
        self.assertEqual(self.cart.cart_items, [self.coffee])

    def test_remove_existing_item(self):
        self.cart.add_item(self.coffee)
        self.cart.add_item(self.bagel)
        self.cart.remove_item("Coffee")
        self.assertEqual(self.cart.cart_items, [self.bagel])

    def test_remove_missing_item(self):
        self.cart.add_item(self.coffee)
        output = StringIO()
        with redirect_stdout(output):
            self.cart.remove_item("Bagel")
        self.assertEqual(output.getvalue(), "Item not found in cart. Nothing removed.\n")
        self.assertEqual(self.cart.cart_items, [self.coffee])

    def test_modify_quantity_only(self):
        self.cart.add_item(self.coffee)
        self.cart.modify_item(ItemToPurchase("Coffee", 0.0, 5))
        self.assertEqual(self.coffee.item_quantity, 5)
        self.assertEqual(self.coffee.item_price, 8.5)
        self.assertEqual(self.coffee.item_description, "Dark roast")

    def test_modify_all_supported_fields(self):
        self.cart.add_item(self.coffee)
        update = ItemToPurchase("Coffee", 10.0, 6, "Medium roast")
        self.cart.modify_item(update)
        self.assertEqual(self.coffee.item_price, 10.0)
        self.assertEqual(self.coffee.item_quantity, 6)
        self.assertEqual(self.coffee.item_description, "Medium roast")

    def test_modify_missing_item(self):
        output = StringIO()
        with redirect_stdout(output):
            self.cart.modify_item(ItemToPurchase("Coffee", 0.0, 5))
        self.assertEqual(output.getvalue(), "Item not found in cart. Nothing modified.\n")

    def test_get_num_items_in_cart(self):
        self.cart.add_item(self.coffee)
        self.cart.add_item(self.bagel)
        self.assertEqual(self.cart.get_num_items_in_cart(), 6)

    def test_get_num_items_empty_cart(self):
        self.assertEqual(self.cart.get_num_items_in_cart(), 0)

    def test_get_cost_of_cart(self):
        self.cart.add_item(self.coffee)
        self.cart.add_item(self.bagel)
        self.assertAlmostEqual(self.cart.get_cost_of_cart(), 30.0)

    def test_get_cost_empty_cart(self):
        self.assertAlmostEqual(self.cart.get_cost_of_cart(), 0.0)

    def test_print_total_empty_cart(self):
        output = StringIO()
        with redirect_stdout(output):
            self.cart.print_total()
        self.assertEqual(
            output.getvalue(),
            "\nJohn Doe's Shopping Cart - November 23, 2026\n"
            "SHOPPING CART IS EMPTY\n"
            "Total: $0.00\n",
        )

    def test_print_total_with_items(self):
        self.cart.add_item(self.coffee)
        self.cart.add_item(self.bagel)
        output = StringIO()
        with redirect_stdout(output):
            self.cart.print_total()
        self.assertIn("John Doe's Shopping Cart - November 23, 2026", output.getvalue())
        self.assertIn("Number of Items: 6", output.getvalue())
        self.assertIn("Coffee 2 @ $8.50 = $17.00", output.getvalue())
        self.assertIn("Bagel 4 @ $3.25 = $13.00", output.getvalue())
        self.assertIn("Total: $30.00", output.getvalue())

    def test_print_descriptions_empty_cart(self):
        output = StringIO()
        with redirect_stdout(output):
            self.cart.print_descriptions()
        self.assertEqual(
            output.getvalue(),
            "\nJohn Doe's Shopping Cart - November 23, 2026\n"
            "SHOPPING CART IS EMPTY\n",
        )

    def test_print_descriptions_with_items(self):
        self.cart.add_item(self.coffee)
        self.cart.add_item(self.bagel)
        output = StringIO()
        with redirect_stdout(output):
            self.cart.print_descriptions()
        self.assertIn("Item Descriptions", output.getvalue())
        self.assertIn("Coffee: Dark roast", output.getvalue())
        self.assertIn("Bagel: Whole wheat", output.getvalue())


class InputHelperTestCase(unittest.TestCase):
    def test_read_float_valid(self):
        with patch("builtins.input", return_value="12.75"):
            self.assertEqual(read_number("Price: ", float), 12.75)

    def test_read_integer_valid(self):
        with patch("builtins.input", return_value="3"):
            self.assertEqual(read_number("Quantity: ", int), 3)

    def test_read_number_retries_negative_value(self):
        with patch("builtins.input", side_effect=["-2", "4"]):
            output = StringIO()
            with redirect_stdout(output):
                result = read_number("Quantity: ", int)
        self.assertEqual(result, 4)
        self.assertIn("Please enter a non-negative number.", output.getvalue())

    def test_read_number_retries_invalid_value(self):
        with patch("builtins.input", side_effect=["abc", "2.5"]):
            output = StringIO()
            with redirect_stdout(output):
                result = read_number("Price: ", float)
        self.assertEqual(result, 2.5)
        self.assertIn("Invalid input. Please try again.", output.getvalue())


if __name__ == "__main__":
    unittest.main()
