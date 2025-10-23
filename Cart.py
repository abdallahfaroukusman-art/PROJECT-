from typing import Dict, List

class Inventory:
    """
    A class to represent the inventory of the store.
    """

    def __init__(self) -> None:
        """
        Initialize inventory with sample data.
        """
        self.products: Dict[str, int] = {
            'apple': 10,
            'banana': 15,
            'orange': 20,
            'milk': 5
        }

    def is_available(self, item: str, quantity: int) -> bool:
        """
        Check if the item is available in the desired quantity.

        :param item: Item name
        :param quantity: Quantity required
        :return: True if available, False otherwise
        """
        return self.products.get(item, 0) >= quantity

    def reduce_stock(self, item: str, quantity: int) -> None:
        """
        Reduce stock of the item after adding to cart.

        :param item: Item name
        :param quantity: Quantity to reduce
        """
        if self.is_available(item, quantity):
            self.products[item] -= quantity

    def increase_stock(self, item: str, quantity: int) -> None:
        """
        Return stock to inventory when item is removed from cart.

        :param item: Item name
        :param quantity: Quantity to increase
        """
        if item in self.products:
            self.products[item] += quantity
        else:
            self.products[item] = quantity

    def get_inventory(self) -> Dict[str, int]:
        """
        Get current inventory.

        :return: Dictionary of items and their quantities
        """
        return self.products.copy()


class ShoppingCart:
    """
    A class to represent a shopping cart.
    """

    def __init__(self, inventory: Inventory) -> None:
        """
        Initialize cart and link it to an inventory.

        :param inventory: Inventory instance to sync with
        """
        self.cart: Dict[str, int] = {}
        self.inventory = inventory

    def add_item(self, item: str, quantity: int) -> bool:
        """
        Add item to cart and update inventory.

        :param item: Item name
        :param quantity: Quantity to add
        :return: True if item added, False if not available
        """
        if self.inventory.is_available(item, quantity):
            self.cart[item] = self.cart.get(item, 0) + quantity
            self.inventory.reduce_stock(item, quantity)
            return True
        return False

    def remove_item(self, item: str, quantity: int) -> bool:
        """
        Remove item from cart and restock inventory.

        :param item: Item name
        :param quantity: Quantity to remove
        :return: True if removed successfully, False otherwise
        """
        if item in self.cart and self.cart[item] >= quantity:
            self.cart[item] -= quantity
            self.inventory.increase_stock(item, quantity)

            if self.cart[item] == 0:
                del self.cart[item]

            return True
        return False

    def view_cart(self) -> Dict[str, int]:
        """
        View contents of the cart.

        :return: Dictionary of cart items and their quantities
        """
        return self.cart.copy()

    def clear_cart(self) -> None:
        """
        Clear the cart and return items to inventory.
        """
        for item, quantity in self.cart.items():
            self.inventory.increase_stock(item, quantity)
        self.cart.clear()


def main() -> None:
    """
    Demonstrate shopping cart functionality.
    """
    inventory = Inventory()
    cart = ShoppingCart(inventory)

    print("Initial Inventory:", inventory.get_inventory())

    print("\nAdding 3 apples:", cart.add_item("apple", 3))
    print("Adding 2 milk:", cart.add_item("milk", 2))

    print("\nCart contents:", cart.view_cart())
    print("Inventory after adding:", inventory.get_inventory())

    print("\nRemoving 1 apple:", cart.remove_item("apple", 1))
    print("Cart contents after removal:", cart.view_cart())
    print("Inventory after removal:", inventory.get_inventory())

    print("\nClearing cart...")
    cart.clear_cart()
    print("Cart contents:", cart.view_cart())
    print("Inventory after clearing:", inventory.get_inventory())


if __name__ == "__main__":
    main()
