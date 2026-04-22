# Final Exam AIDI 2004 - Griff

class InventoryTracker:
    def __init__(self):
        self.inventory = {}
    
    def addItem(self, name, quantity):
        """Add an item to the inventory"""
        self.inventory[name] = quantity
        return f"Added {quantity} of {name}"