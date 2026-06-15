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
