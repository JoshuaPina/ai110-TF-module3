"""
Unit tests for ByteBites backend models

This test suite validates all four core classes and their interactions:
- Item: Food product data model
- Inventory: Collection management and filtering
- Transaction: Order processing and cost computation
- Customer: User profiles and purchase history tracking
"""

import pytest
from models import Item, Inventory, Transaction, Customer


# ==============================================================================
# ITEM TESTS - Validate Food Product Data Model
# ==============================================================================

def test_item_creation_with_all_attributes():
    """Verify that an Item stores name, price, category, and popularity_rating."""
    item = Item("Burger", 12.99, "Sandwiches", 4.8)
    assert item.name == "Burger"
    assert item.price == 12.99
    assert item.category == "Sandwiches"
    assert item.popularity_rating == 4.8


# ==============================================================================
# INVENTORY TESTS - Validate Collection Management and Filtering
# ==============================================================================

def test_inventory_add_item_increases_collection():
    """Verify that add_item() adds an item to the inventory."""
    inventory = Inventory()
    item = Item("Fries", 4.99, "Sides", 4.5)
    inventory.add_item(item)
    assert len(inventory.get_all_items()) == 1
    assert inventory.get_all_items()[0] == item


def test_inventory_get_all_items_returns_all_added_items():
    """Verify that get_all_items() returns all items in the correct order."""
    inventory = Inventory()
    item1 = Item("Burger", 12.99, "Sandwiches", 4.8)
    item2 = Item("Fries", 4.99, "Sides", 4.5)
    item3 = Item("Soda", 2.99, "Beverages", 4.0)
    
    inventory.add_item(item1)
    inventory.add_item(item2)
    inventory.add_item(item3)
    
    all_items = inventory.get_all_items()
    assert len(all_items) == 3
    assert all_items[0] == item1
    assert all_items[1] == item2
    assert all_items[2] == item3


def test_filter_items_by_category_returns_only_matching_items():
    """Verify that filter_by_category() returns only items in the specified category."""
    inventory = Inventory()
    sandwich1 = Item("Turkey", 8.99, "Sandwiches", 4.5)
    sandwich2 = Item("Italian", 9.49, "Sandwiches", 4.7)
    beverage = Item("Lemonade", 3.99, "Beverages", 4.2)
    
    inventory.add_item(sandwich1)
    inventory.add_item(sandwich2)
    inventory.add_item(beverage)
    
    sandwiches = inventory.filter_by_category("Sandwiches")
    assert len(sandwiches) == 2
    assert sandwich1 in sandwiches
    assert sandwich2 in sandwiches
    assert beverage not in sandwiches


def test_filter_category_returns_empty_list_when_no_matches():
    """Verify that filter_by_category() returns an empty list when no items match."""
    inventory = Inventory()
    inventory.add_item(Item("Burger", 12.99, "Sandwiches", 4.8))
    inventory.add_item(Item("Fries", 4.99, "Sides", 4.5))
    
    desserts = inventory.filter_by_category("Desserts")
    assert len(desserts) == 0
    assert desserts == []


def test_filter_category_is_case_sensitive():
    """Verify that filter_by_category() requires exact category name match."""
    inventory = Inventory()
    inventory.add_item(Item("Burger", 12.99, "Sandwiches", 4.8))
    
    # Lowercase doesn't match capitalized category
    lowercase_result = inventory.filter_by_category("sandwiches")
    assert len(lowercase_result) == 0


# ==============================================================================
# TRANSACTION TESTS - Validate Order Processing and Total Calculation
# ==============================================================================

def test_transaction_total_with_multiple_items():
    """Verify that compute_total_cost() correctly sums multiple item prices."""
    customer = Customer("Alice")
    item1 = Item("Burger", 12.99, "Sandwiches", 4.8)
    item2 = Item("Fries", 4.99, "Sides", 4.5)
    item3 = Item("Soda", 2.99, "Beverages", 4.0)
    
    transaction = Transaction(customer, [item1, item2, item3])
    
    expected_total = 12.99 + 4.99 + 2.99  # $20.97
    assert transaction.total_cost == expected_total
    assert abs(transaction.total_cost - 20.97) < 0.01  # Account for floating point


def test_transaction_total_is_zero_with_empty_items():
    """Verify that compute_total_cost() returns 0.0 when no items are selected."""
    customer = Customer("Bob")
    transaction = Transaction(customer, [])
    assert transaction.total_cost == 0.0


def test_transaction_total_with_single_item():
    """Verify that compute_total_cost() correctly calculates total for a single item."""
    customer = Customer("Charlie")
    item = Item("Burger", 12.99, "Sandwiches", 4.8)
    
    transaction = Transaction(customer, [item])
    assert transaction.total_cost == 12.99


def test_transaction_get_selected_items_returns_items_in_order():
    """Verify that get_selected_items() returns the exact items added to transaction."""
    customer = Customer("Diana")
    item1 = Item("Burger", 12.99, "Sandwiches", 4.8)
    item2 = Item("Fries", 4.99, "Sides", 4.5)
    items = [item1, item2]
    
    transaction = Transaction(customer, items)
    selected = transaction.get_selected_items()
    
    assert len(selected) == 2
    assert selected[0] == item1
    assert selected[1] == item2


# ==============================================================================
# CUSTOMER TESTS - Validate User Profiles and Purchase History
# ==============================================================================

def test_customer_creation_with_name():
    """Verify that a Customer stores their name and starts with empty purchase history."""
    customer = Customer("Eve")
    assert customer.name == "Eve"
    assert len(customer.get_purchase_history()) == 0


def test_customer_verify_user_returns_true_with_valid_name():
    """Verify that verify_user() returns True when customer has a non-empty name."""
    customer = Customer("Frank")
    assert customer.verify_user() is True


def test_customer_verify_user_returns_false_with_empty_name():
    """Verify that verify_user() returns False when customer name is empty."""
    customer = Customer("")
    assert customer.verify_user() is False


def test_customer_add_purchase_stores_transaction():
    """Verify that add_purchase() adds a transaction to the purchase history."""
    customer = Customer("Grace")
    item = Item("Burger", 12.99, "Sandwiches", 4.8)
    transaction = Transaction(customer, [item])
    
    customer.add_purchase(transaction)
    history = customer.get_purchase_history()
    
    assert len(history) == 1
    assert history[0] == transaction


def test_customer_purchase_history_tracks_multiple_transactions():
    """Verify that get_purchase_history() returns all transactions in order."""
    customer = Customer("Henry")
    item1 = Item("Burger", 12.99, "Sandwiches", 4.8)
    item2 = Item("Fries", 4.99, "Sides", 4.5)
    
    transaction1 = Transaction(customer, [item1])
    transaction2 = Transaction(customer, [item2])
    
    customer.add_purchase(transaction1)
    customer.add_purchase(transaction2)
    
    history = customer.get_purchase_history()
    assert len(history) == 2
    assert history[0] == transaction1
    assert history[1] == transaction2


# ==============================================================================
# INTEGRATION TESTS - Validate Cross-Class Interactions
# ==============================================================================

def test_full_ordering_workflow():
    """Verify that the complete ordering workflow functions correctly from menu to checkout."""
    # Setup: Create inventory with items
    inventory = Inventory()
    sandwich = Item("Turkey Sandwich", 8.99, "Sandwiches", 4.5)
    drink = Item("Lemonade", 3.99, "Beverages", 4.2)
    side = Item("Chips", 1.99, "Sides", 3.8)
    
    inventory.add_item(sandwich)
    inventory.add_item(drink)
    inventory.add_item(side)
    
    # Step 1: Filter to show sandwiches
    sandwiches = inventory.filter_by_category("Sandwiches")
    assert len(sandwiches) == 1
    
    # Step 2: Create customer and build order
    customer = Customer("Iris")
    assert customer.verify_user() is True
    
    # Step 3: Create transaction with selected items
    order_items = [sandwich, drink, side]
    transaction = Transaction(customer, order_items)
    
    # Step 4: Verify total calculation
    expected_total = 8.99 + 3.99 + 1.99  # $14.97
    assert abs(transaction.total_cost - 14.97) < 0.01
    
    # Step 5: Record purchase in customer history
    customer.add_purchase(transaction)
    history = customer.get_purchase_history()
    assert len(history) == 1
    assert history[0].total_cost == transaction.total_cost
