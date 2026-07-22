# 📘 Database Design

# RetailSense AI

### AI-Powered Retail Intelligence Platform

| **Attribute** | **Details** |
|--------------|-------------|
| **Version** | 1.0 |
| **Document Type** | Database Design |
| **Prepared By** | Priyanjal Paliwal |
| **Date** | July 2026 |
| **Status** | Draft |

---

# Table of Contents

1. Introduction
2. Database Overview
3. Database Technology
4. Database Design Principles
5. Tables
6. Relationships
7. Constraints
8. Indexing Strategy
9. Future Database Improvements
10. Conclusion

---

# 1. Introduction

This document defines the database structure of RetailSense AI.

The database stores all business information including products, inventory, customers, customer credit (Udhar), prediction history, and machine learning training logs.

Version 1 uses SQLite for simplicity and portability. Future versions can migrate to PostgreSQL without major architectural changes.

---

# 2. Database Overview

The database contains the following entities:

- Users
- Products
- Inventory
- Customers
- Customer Credit (Udhar)
- Prediction History
- Training Logs

The database follows Third Normal Form (3NF) to reduce redundancy and improve maintainability.

---

# 3. Database Technology

Current Database

- SQLite

Future Database

- PostgreSQL

ORM

- SQLAlchemy (FastAPI)

---

# 4. Database Design Principles

The database is designed according to the following principles:

- Normalization
- Data Integrity
- Scalability
- Performance
- Referential Integrity
- Easy Maintenance

---

# 5. Tables

---

## Table: Users

Purpose

Stores administrator login information.

| Column | Data Type | Constraint |
|---------|-----------|------------|
| user_id | INTEGER | Primary Key |
| username | TEXT | Unique |
| password_hash | TEXT | Not Null |
| created_at | DATETIME | Default Current Timestamp |

---

## Table: Products

Purpose

Stores all available products.

| Column | Data Type | Constraint |
|---------|-----------|------------|
| product_id | INTEGER | Primary Key |
| product_name | TEXT | Not Null |
| category | TEXT | Not Null |
| brand | TEXT | Nullable |
| purchase_price | REAL | Not Null |
| selling_price | REAL | Not Null |
| unit | TEXT | Not Null |
| created_at | DATETIME | Default Timestamp |

---

## Table: Inventory

Purpose

Stores stock information.

| Column | Data Type | Constraint |
|---------|-----------|------------|
| inventory_id | INTEGER | Primary Key |
| product_id | INTEGER | Foreign Key |
| quantity | INTEGER | Not Null |
| last_updated | DATETIME | Not Null |

---

## Table: Customers

Purpose

Stores customer information.

| Column | Data Type | Constraint |
|---------|-----------|------------|
| customer_id | INTEGER | Primary Key |
| customer_name | TEXT | Not Null |
| phone | TEXT | Nullable |
| address | TEXT | Nullable |
| created_at | DATETIME | Default Timestamp |

---

## Table: Udhar

Purpose

Stores customer credit records.

| Column | Data Type | Constraint |
|---------|-----------|------------|
| udhar_id | INTEGER | Primary Key |
| customer_id | INTEGER | Foreign Key |
| amount | REAL | Not Null |
| due_date | DATE | Nullable |
| payment_status | TEXT | Pending/Paid |
| created_at | DATETIME | Default Timestamp |

---

## Table: Prediction_History

Purpose

Stores all ML predictions.

| Column | Data Type | Constraint |
|---------|-----------|------------|
| prediction_id | INTEGER | Primary Key |
| prediction_type | TEXT | Not Null |
| input_data | TEXT | JSON |
| prediction_result | TEXT | Not Null |
| confidence | REAL | Nullable |
| created_at | DATETIME | Default Timestamp |

---

## Table: Training_Logs

Purpose

Stores ML model training history.

| Column | Data Type | Constraint |
|---------|-----------|------------|
| training_id | INTEGER | Primary Key |
| model_name | TEXT | Not Null |
| dataset_size | INTEGER | Not Null |
| accuracy | REAL | Nullable |
| training_date | DATETIME | Default Timestamp |
| model_version | TEXT | Not Null |

---

# 6. Relationships

Users

↓

Products

↓

Inventory

Customers

↓

Udhar

Prediction History references business data but remains independent.

Training Logs store model metadata only.

---

# 7. Constraints

Primary Keys

- Every table has a primary key.

Foreign Keys

- Inventory → Products
- Udhar → Customers

Unique Constraints

- Username

Not Null Constraints

- Product Name
- Quantity
- Selling Price
- Purchase Price

---

# 8. Indexing Strategy

Indexes should be created on:

- Product Name
- Customer Name
- Prediction Date
- Training Date
- Inventory Product ID

---

# 9. Future Database Improvements

Future versions may include:

- Supplier Table
- Sales Table
- Purchase Orders
- Employee Table
- Audit Logs
- Multi-store Database
- Warehouse Management

---

# 10. Conclusion

The RetailSense AI database follows a normalized, scalable, and maintainable design. The schema supports current business requirements while remaining flexible for future enhancements such as PostgreSQL migration and multi-store support.

---

# Document Approval

| Role | Name | Status |
|------|------|--------|
| Project Owner | Priyanjal Paliwal | ✅ Approved |
| Version | 1.0 | Initial Draft |
| Last Updated | July 2026 | Active |