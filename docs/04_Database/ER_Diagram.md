# 📘 Entity Relationship (ER) Diagram

# RetailSense AI

### AI-Powered Retail Intelligence Platform

| **Attribute** | **Details** |
|--------------|-------------|
| **Version** | 1.0 |
| **Document Type** | Entity Relationship Diagram |
| **Prepared By** | Priyanjal Paliwal |
| **Date** | July 2026 |

---

# 1. Introduction

This document describes the relationships between the entities in the RetailSense AI database.

The ER Diagram provides a visual understanding of how business data is connected.

---

# 2. ER Diagram

```text
                 +-------------+
                 |    Users    |
                 +-------------+
                 | user_id PK  |
                 | username    |
                 | password    |
                 +-------------+

                        |

                        |

                 +-------------+
                 |  Products   |
                 +-------------+
                 | product_id  |
                 | name        |
                 | category    |
                 | brand       |
                 +-------------+
                        |
                        | 1
                        |
                        |<----------------------+
                        |                       |
                        |                      *
                 +-------------+               |
                 | Inventory   |               |
                 +-------------+               |
                 | inventory_id|               |
                 | product_id FK-------------->|
                 | quantity    |
                 +-------------+

+-------------+
| Customers   |
+-------------+
| customer_id |
| name        |
| phone       |
+-------------+
        |
        |1
        |
        |<----------------------+
        |                       |
        |                      *
+-------------+                 |
|   Udhar     |                 |
+-------------+                 |
| udhar_id    |                 |
| customer_id FK---------------->|
| amount      |
| status      |
+-------------+

+----------------------+
| Prediction History   |
+----------------------+
| prediction_id        |
| prediction_type      |
| result               |
| confidence           |
+----------------------+

+----------------------+
| Training Logs        |
+----------------------+
| training_id          |
| model_name           |
| accuracy             |
| model_version        |
+----------------------+
```

---

# 3. Relationship Summary

| Parent | Child | Relationship |
|---------|-------|--------------|
| Products | Inventory | One-to-One (Version 1) |
| Customers | Udhar | One-to-Many |
| Users | Products | One-to-Many (Management) |

---

# 4. Entity Description

## Users

Stores administrator login information.

## Products

Stores product information.

## Inventory

Stores stock quantity for products.

## Customers

Stores customer details.

## Udhar

Stores customer credit records.

## Prediction History

Stores ML prediction results.

## Training Logs

Stores machine learning training history.

---

# 5. Future Expansion

Future entities may include:

- Suppliers
- Sales
- Purchase Orders
- Employees
- Warehouses
- Notifications

---

# Conclusion

The ER Diagram demonstrates the logical relationships among all entities in RetailSense AI and serves as the foundation for implementing the SQLite database.

---

# Document Approval

| Role | Name | Status |
|------|------|--------|
| Project Owner | Priyanjal Paliwal | ✅ Approved |
| Version | 1.0 | Initial Draft |
| Last Updated | July 2026 | Active |