# ByteBites Backend Design

## UML Class Diagram

```mermaid
classDiagram
    class Customer {
        -name: string
        -purchase_history: list[Transaction]
        +add_purchase(transaction: Transaction)
        +get_purchase_history(): list[Transaction]
        +verify_user(): bool
    }
    
    class Item {
        -name: string
        -price: float
        -category: string
        -popularity_rating: float
    }
    
    class Inventory {
        -items: list[Item]
        +add_item(item: Item)
        +get_all_items(): list[Item]
        +filter_by_category(category: string): list[Item]
    }
    
    class Transaction {
        -selected_items: list[Item]
        -total_cost: float
        -customer: Customer
        +compute_total_cost(): float
        +get_selected_items(): list[Item]
    }
    
    Customer "1" -- "*" Transaction: makes
    Transaction "*" -- "*" Item: contains
    Inventory "1" -- "*" Item: manages
```

## Class Descriptions

1. **Customer** - Represents application users with their names and purchase history to verify they are legitimate users.
2. **Item** - Represents individual food products with their name, price, category, and popularity metrics for browsing.
3. **Inventory** - Manages the complete collection of food items and enables filtering and retrieval by category.
4. **Transaction** - Encapsulates a customer's order by grouping selected items and calculating the total purchase cost.

## Feature Request Alignment

### Customer
- **Required**: name, purchase history to verify real users
- **Implemented**: name (string), purchase_history (list[Transaction])
- **Methods**: add_purchase(), get_purchase_history(), verify_user()
- **Status**: ✓ Complete

### Item
- **Required**: name, price, category, popularity rating
- **Implemented**: All four attributes with proper types
- **Status**: ✓ Complete

### Inventory
- **Required**: manages all items, filters by category
- **Implemented**: items collection, filter_by_category() method
- **Methods**: add_item(), get_all_items(), filter_by_category()
- **Status**: ✓ Complete

### Transaction
- **Required**: stores selected items, computes total cost
- **Implemented**: selected_items (list[Item]), total_cost (float)
- **Methods**: compute_total_cost(), get_selected_items()
- **Status**: ✓ Complete

## Design Decisions

- **Item as Data Object**: Item class contains no methods; it is a pure data model representing food products.
- **Inventory Management**: Focused on core operations (add, retrieve, filter) without unnecessary modifications.
- **Transaction Immutability**: Transaction items are set once and managed through compute/retrieve operations.
- **Type Safety**: All method signatures include parameter and return types for clear implementation guidance.
- **Customer Relationship**: Each Transaction references its associated Customer for order tracking.

---

**Status**: Design complete and ready for implementation.
