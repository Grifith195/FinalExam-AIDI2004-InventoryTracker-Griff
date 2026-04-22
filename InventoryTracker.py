# Final Exam AIDI 2004 - Griff

class InventoryTracker:
    def __init__(self):
        self.inventory = {}
    
    def addItem(self, name, quantity):
        """Add an item to the inventory"""
        self.inventory[name] = quantity
        return f"Added {quantity} of {name}"
    
    def updateStock(self, item_name, new_quantity):
        """Update the quantity of an existing item in inventory"""
        if item_name in self.inventory:
            self.inventory[item_name] = new_quantity
            return f"Updated {item_name} to {new_quantity}"
        else:
            return f"{item_name} not found in inventory"