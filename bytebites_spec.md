Client Feature Request

We need to build the backend logic for the ByteBites app. The system needs to manage our customers, tracking their names and their past purchase history so the system can verify they are real users.

These customers need to browse specific food items (like a "Spicy Burger" or "Large Soda"), so we must track the name, price, category, and popularity rating for every item we sell.

We also need a way to manage the full collection of items — a digital list that holds all items and lets us filter by category such as "Drinks" or "Desserts".

Finally, when a user picks items, we need to group them into a single transaction. This transaction object should store the selected items and compute the total cost.

### Candidate Classes

1. **Customer** - Represents users with name and purchase history to verify they are real users
2. **Item** - Represents individual food items with name, price, category, and popularity rating
3. **Inventory** - Manages the full collection of items and allows filtering by category
4. **Transaction** - Groups selected items into a single order and computes the total cost

### UML Class Diagram

```mermaid
classDiagram
    class Customer {
        -name: string
        -purchase_history: list[Transaction]
        +add_purchase(transaction)
        +get_history()
        +verify_user()
    }
    
    class Item {
        -name: string
        -price: float
        -category: string
        -popularity_rating: float
        +get_name()
        +get_price()
        +get_category()
        +get_rating()
    }
    
    class Inventory {
        -items: list[Item]
        +add_item(item)
        +remove_item(item)
        +get_all_items()
        +filter_by_category(category)
    }
    
    class Transaction {
        -selected_items: list[Item]
        -total_cost: float
        -customer: Customer
        +add_item(item)
        +remove_item(item)
        +compute_total_cost()
        +get_total()
    }
    
    Customer "1" -- "*" Transaction: makes
    Transaction "*" -- "*" Item: contains
    Inventory "1" -- "*" Item: manages
```
