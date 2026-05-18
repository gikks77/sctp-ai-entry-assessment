# Create an empty list to store inventory items.
inventory = []


def addItem(itemName):
    # Add the item if it is not already in the list.
    if itemName not in inventory:
        inventory.append(itemName)
    else:
        # Print a message if the item already exists.
        print(itemName + " is already in inventory.")


def listInventory():
    # Print a message if there are no items.
    if len(inventory) == 0:
        print("Inventory is empty.")
    else:
        # Print all items in the inventory.
        print("Inventory:", inventory)


# Test the functions
addItem("Laptop")
addItem("Mouse")
addItem("Keyboard")
addItem("Mouse")   # Duplicate item
listInventory()