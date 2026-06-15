"""
ByteBites Backend Models

This module defines the core data models for the ByteBites application:

1. Customer - Represents application users with their names and purchase history
   to verify they are legitimate users.

2. Item - Represents individual food products with name, price, category, and
   popularity rating for browsing and selection.

3. Inventory - Manages the complete collection of food items and enables
   filtering and retrieval by category.

4. Transaction - Encapsulates a customer's order by grouping selected items
   and calculating the total purchase cost.

See bytebites_design.md for the complete UML class diagram and design documentation.
"""

# ==============================================================================
# IMPLEMENTATION PLAN FOR BYTEBITES BACKEND
# ==============================================================================

"""
HIGH-LEVEL IMPLEMENTATION PLAN
===============================

## Phase 1: Item Class (Foundation)
   Purpose: Pure data model for food products
   
   Attributes:
   - name: string              [Feature: "track the name"]
   - price: float              [Feature: "track the price"]
   - category: string          [Feature: "track the category"]
   - popularity_rating: float  [Feature: "track the popularity rating"]
   
   Methods: NONE (data object, no business logic)
   
   Justification: Item is a simple data container. No methods are needed.

---

## Phase 2: Inventory Class (Collection Management)
   Purpose: Manages all food items and enables filtering
   
   Attributes:
   - items: list[Item]  [Feature: "digital list that holds all items"]
   
   Methods:
   - add_item(item: Item)
     [Feature: "manage the full collection of items"]
   
   - get_all_items(): list[Item]
     [Feature: "holds all items" - retrieval capability]
   
   - filter_by_category(category: string): list[Item]
     [Feature: "filter by category such as 'Drinks' or 'Desserts'"]
   
   Justification: Inventory is the single source of truth for all items.
   It provides core collection operations without unnecessary deletions.

---

## Phase 3: Transaction Class (Order Management)
   Purpose: Groups items into a single order and computes costs
   
   Attributes:
   - selected_items: list[Item]  [Feature: "store the selected items"]
   - total_cost: float           [Feature: "compute the total cost"]
   - customer: Customer          [Design: Customer creates Transactions]
   
   Methods:
   - compute_total_cost(): float
     [Feature: "compute the total cost"]
     Logic: Sum all item prices in selected_items
   
   - get_selected_items(): list[Item]
     [Design: Retrieve items from a transaction]
   
   Justification: Transaction represents a completed order. It stores items
   once and provides computed totals without modification methods.

---

## Phase 4: Customer Class (User Management)
   Purpose: Tracks users and their purchase history
   
   Attributes:
   - name: string                           [Feature: "tracking their names"]
   - purchase_history: list[Transaction]    [Feature: "past purchase history"]
   
   Methods:
   - add_purchase(transaction: Transaction)
     [Feature: "system can verify they are real users"]
     Logic: Append transaction to purchase_history
   
   - get_purchase_history(): list[Transaction]
     [Design: Retrieve customer's transactions]
   
   - verify_user(): bool
     [Feature: "verify they are real users"]
     Logic: Check if customer has at least one purchase or name is set
   
   Justification: Customer aggregates user data and purchase records. The
   verify_user() method enables user validation as specified in requirements.

---

## RELATIONSHIPS (from UML diagram):

1. Customer "1" -- "*" Transaction: makes
   [Feature: "when a user picks items, we need to group them into a single 
    transaction" - implies customer creates transactions]

2. Transaction "*" -- "*" Item: contains
   [Feature: "transaction object should store the selected items"]

3. Inventory "1" -- "*" Item: manages
   [Feature: "manage the full collection of items"]

---

## IMPLEMENTATION CHECKLIST:

[ ] Item class with 4 attributes, no methods
[ ] Inventory class managing items with 3 methods
[ ] Transaction class with 2 attributes (items, total_cost), customer ref, 2 methods
[ ] Customer class with 2 attributes (name, history), 3 methods
[ ] Test: Item creation
[ ] Test: Inventory add/get/filter operations
[ ] Test: Transaction cost computation
[ ] Test: Customer purchase tracking and verification
[ ] Integration: Verify all class relationships work correctly

"""


# ==============================================================================
# CLASS DEFINITIONS
# ==============================================================================


class Item:
    """
    Represents a food product available in ByteBites.
    
    Attributes:
        name (str): The name of the food item
        price (float): The price of the item
        category (str): The category of the item (e.g., "Drinks", "Desserts")
        popularity_rating (float): Popularity rating for the item
    """
    
    def __init__(self, name: str, price: float, category: str, popularity_rating: float):
        """Initialize a new Item with food product data."""
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating


class Inventory:
    """
    Manages the collection of all food items available in ByteBites.
    
    Attributes:
        items (list[Item]): List of all items in the inventory
    """
    
    def __init__(self):
        """Initialize an empty Inventory."""
        self.items: list = []
    
    def add_item(self, item: 'Item') -> None:
        """
        Add an item to the inventory.
        
        Args:
            item (Item): The item to add
        """
        self.items.append(item)
    
    def get_all_items(self) -> list:
        """
        Retrieve all items in the inventory.
        
        Returns:
            list[Item]: All items in the inventory
        """
        return self.items
    
    def filter_by_category(self, category: str) -> list:
        """
        Filter items by category.
        
        Args:
            category (str): The category to filter by
            
        Returns:
            list[Item]: Items matching the specified category
        """
        return [item for item in self.items if item.category == category]


class Transaction:
    """
    Represents a customer order with selected items and total cost.
    
    Attributes:
        selected_items (list[Item]): Items included in this transaction
        total_cost (float): Total cost of the transaction
        customer (Customer): The customer who made this transaction
    """
    
    def __init__(self, customer: 'Customer', selected_items: list):
        """Initialize a new Transaction with customer and items."""
        self.customer = customer
        self.selected_items = selected_items
        self.total_cost = self.compute_total_cost()
    
    def compute_total_cost(self) -> float:
        """
        Compute the total cost of all items in the transaction.
        
        Returns:
            float: The total cost
        """
        return sum(item.price for item in self.selected_items)
    
    def get_selected_items(self) -> list:
        """
        Retrieve the items selected in this transaction.
        
        Returns:
            list[Item]: The selected items
        """
        return self.selected_items


class Customer:
    """
    Represents a ByteBites customer with their profile and purchase history.
    
    Attributes:
        name (str): The customer's name
        purchase_history (list[Transaction]): List of all transactions made by this customer
    """
    
    def __init__(self, name: str):
        """Initialize a new Customer with a name."""
        self.name = name
        self.purchase_history: list = []
    
    def add_purchase(self, transaction: 'Transaction') -> None:
        """
        Add a completed transaction to the customer's purchase history.
        
        Args:
            transaction (Transaction): The transaction to add
        """
        self.purchase_history.append(transaction)
    
    def get_purchase_history(self) -> list:
        """
        Retrieve the customer's purchase history.
        
        Returns:
            list[Transaction]: All transactions made by this customer
        """
        return self.purchase_history
    
    def verify_user(self) -> bool:
        """
        Verify that this customer is a real user based on their profile.
        
        Returns:
            bool: True if customer has a name and/or purchase history, False otherwise
        """
        return bool(self.name and len(self.name) > 0)


# ==============================================================================
# SCENARIO: BYTEBITES ORDERING WORKFLOW
# ==============================================================================
"""
This scenario demonstrates the ByteBites system in action:
1. Building an inventory with items from multiple categories
2. Filtering items by category for menu display
3. Creating customer orders with selected items
4. Computing total order cost
5. Tracking purchase history

Run this script to verify all core functionality.
"""

if __name__ == "__main__":
    print("=" * 70)
    print("BYTEBITES ORDERING SYSTEM - SCENARIO WALKTHROUGH")
    print("=" * 70)
    
    # Step 1: Create Inventory and Add Items
    print("\n[STEP 1] Building the Inventory...")
    inventory = Inventory()
    
    # Add sandwiches
    sandwich1 = Item("Classic Turkey", 8.99, "Sandwiches", 4.5)
    sandwich2 = Item("Spicy Italian", 9.49, "Sandwiches", 4.7)
    
    # Add beverages
    beverage1 = Item("Fresh Lemonade", 3.99, "Beverages", 4.2)
    beverage2 = Item("Iced Tea", 2.99, "Beverages", 4.0)
    
    # Add sides
    side1 = Item("Chips", 1.99, "Sides", 3.8)
    side2 = Item("Pickle Spear", 0.99, "Sides", 3.5)
    
    items_to_add = [sandwich1, sandwich2, beverage1, beverage2, side1, side2]
    for item in items_to_add:
        inventory.add_item(item)
    
    print(f"✓ Added {len(inventory.get_all_items())} items to inventory")
    
    # Step 2: Display Menu by Category Using Filtering
    print("\n[STEP 2] Displaying Menu by Category...")
    categories = ["Sandwiches", "Beverages", "Sides"]
    
    for category in categories:
        filtered_items = inventory.filter_by_category(category)
        print(f"\n  {category}:")
        for item in filtered_items:
            print(f"    - {item.name}: ${item.price:.2f} (Rating: {item.popularity_rating}⭐)")
    
    # Step 3: Create a Customer
    print("\n[STEP 3] Creating Customer Profile...")
    customer = Customer("Alice Johnson")
    print(f"✓ Customer created: {customer.name}")
    print(f"✓ User verified: {customer.verify_user()}")
    
    # Step 4: First Order - Customer selects items
    print("\n[STEP 4] Processing First Order...")
    first_order_items = [sandwich1, beverage1, side1]
    first_transaction = Transaction(customer, first_order_items)
    
    print(f"  Items ordered:")
    for item in first_transaction.get_selected_items():
        print(f"    - {item.name}: ${item.price:.2f}")
    print(f"  Order Total: ${first_transaction.total_cost:.2f}")
    
    customer.add_purchase(first_transaction)
    
    # Step 5: Second Order - Different selection
    print("\n[STEP 5] Processing Second Order...")
    second_order_items = [sandwich2, beverage2, side2]
    second_transaction = Transaction(customer, second_order_items)
    
    print(f"  Items ordered:")
    for item in second_transaction.get_selected_items():
        print(f"    - {item.name}: ${item.price:.2f}")
    print(f"  Order Total: ${second_transaction.total_cost:.2f}")
    
    customer.add_purchase(second_transaction)
    
    # Step 6: Review Purchase History
    print("\n[STEP 6] Reviewing Purchase History...")
    history = customer.get_purchase_history()
    print(f"✓ {customer.name} has made {len(history)} orders:")
    
    total_spent = 0
    for i, transaction in enumerate(history, 1):
        print(f"\n  Order #{i}:")
        print(f"    Items: {len(transaction.get_selected_items())} items")
        print(f"    Total: ${transaction.total_cost:.2f}")
        total_spent += transaction.total_cost
    
    print(f"\n  Lifetime Spending: ${total_spent:.2f}")
    
    print("\n" + "=" * 70)
    print("✓ SCENARIO COMPLETE - All ByteBites functionality demonstrated!")
    print("=" * 70)
