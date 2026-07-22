# 📘 System Architecture

# RetailSense AI

### AI-Powered Retail Intelligence Platform

| **Attribute** | **Details** |
|--------------|-------------|
| **Version** | 1.0 |
| **Document Type** | System Architecture |
| **Prepared By** | Priyanjal Paliwal |
| **Date** | July 2026 |
| **Status** | Draft |

---

# Table of Contents

1. Introduction
2. System Overview
3. Architectural Principles
4. System Components
5. Layered Architecture
6. Module Architecture
7. Request Processing Flow
8. Machine Learning Architecture
9. AI Assistant Architecture
10. Data Flow
11. Error Handling
12. Security
13. Scalability
14. Future Architecture
15. Conclusion

---

# 1. Introduction

The System Architecture document describes the internal design of RetailSense AI. It defines how different software modules communicate, how business logic is processed, and how Machine Learning integrates with the application.

The architecture follows a modular layered design to improve maintainability, scalability, and future expansion.

---

# 2. System Overview

RetailSense AI consists of the following major components:

- Streamlit Frontend
- FastAPI Backend
- SQLite Database
- Machine Learning Engine
- Ollama AI Assistant

The frontend communicates only with the FastAPI backend. The backend handles all business logic, database operations, prediction requests, and AI explanations.

---

# 3. Architectural Principles

RetailSense AI follows these software engineering principles:

- Modular Design
- Separation of Concerns
- Layered Architecture
- Reusable Components
- Loose Coupling
- High Cohesion
- Scalable Design
- Maintainable Codebase

---

# 4. System Components

## Presentation Layer

Technology

- Streamlit

Responsibilities

- Dashboard
- Product Management
- Customer Management
- Inventory Management
- Prediction Interface
- Reports
- AI Chat Interface

---

## Application Layer

Technology

- FastAPI

Responsibilities

- API Routing
- Authentication
- Validation
- Business Logic
- ML Integration
- AI Integration

---

## Data Layer

Technology

- SQLite

Responsibilities

- Product Storage
- Customer Storage
- Inventory Storage
- Prediction History
- Training Logs

---

## Machine Learning Layer

Technology

- Scikit-learn

Responsibilities

- Data Preprocessing
- Feature Engineering
- Model Loading
- Prediction
- Evaluation

---

## AI Layer

Technology

- Ollama

Responsibilities

- Explain Predictions
- Business Suggestions
- AI Insights
- Natural Language Responses

---

# 5. Layered Architecture

```
+------------------------------------------------------+
|                Presentation Layer                    |
|                Streamlit Frontend                    |
+------------------------------------------------------+
                       │
                       ▼
+------------------------------------------------------+
|                API Layer (FastAPI)                   |
+------------------------------------------------------+
                       │
                       ▼
+------------------------------------------------------+
|             Business Service Layer                   |
| Product | Inventory | Customer | Prediction | AI     |
+------------------------------------------------------+
                       │
                       ▼
+------------------------------------------------------+
|             Repository / Data Access Layer           |
+------------------------------------------------------+
                       │
                       ▼
+------------------------------------------------------+
|                  SQLite Database                     |
+------------------------------------------------------+
                       │
                       ▼
+------------------------------------------------------+
|        Machine Learning & Ollama AI Layer            |
+------------------------------------------------------+
```

---

# 6. Module Architecture

## Product Module

Responsibilities

- Add Products
- Update Products
- Delete Products
- Search Products

---

## Inventory Module

Responsibilities

- Update Stock
- Low Stock Detection
- Inventory Reports
- Inventory Prediction

---

## Customer Module

Responsibilities

- Customer Registration
- Customer History
- Customer Credit
- Payment Tracking

---

## Prediction Module

Responsibilities

- Inventory Demand Prediction
- Customer Payment Risk Prediction

---

## Dashboard Module

Responsibilities

- KPIs
- Charts
- Business Insights
- Prediction Summary

---

## AI Assistant Module

Responsibilities

- Explain Predictions
- Business Recommendations
- Answer User Questions

---

# 7. Request Processing Flow

Example: Inventory Prediction

```
Store Owner

↓

Streamlit Form

↓

FastAPI API

↓

Input Validation

↓

Feature Engineering

↓

Load ML Model

↓

Prediction

↓

Save Prediction History

↓

Generate AI Explanation

↓

Return Response

↓

Display Result
```

---

# 8. Machine Learning Architecture

RetailSense AI contains two independent ML pipelines.

## Inventory Prediction Pipeline

Input

- Product
- Current Stock
- Sales History
- Season
- Product Category

↓

Data Cleaning

↓

Feature Engineering

↓

Model

↓

Prediction

↓

Save Result

---

## Payment Risk Prediction Pipeline

Input

- Customer
- Purchase Frequency
- Credit Amount
- Payment History

↓

Feature Engineering

↓

Classification Model

↓

Risk Category

↓

Save Result

---

# 9. AI Assistant Architecture

Ollama receives:

- Prediction Output
- Product Details
- Customer Details

Ollama returns:

- Explanation
- Business Insight
- Recommendation

Example

Prediction

Low Stock Expected

↓

Ollama

"Demand is expected to increase because sales have increased over the last two weeks."

---

# 10. Data Flow

```
Store Owner
      │
      ▼
Streamlit
      │
REST API
      │
      ▼
FastAPI
      │
 ┌────┴─────────────┐
 ▼                  ▼
SQLite         ML Model
                     │
                     ▼
               Prediction
                     │
                     ▼
                 Ollama
                     │
                     ▼
             Streamlit Dashboard
```

---

# 11. Error Handling

The system handles:

- Invalid Input
- Missing Fields
- Database Failure
- Model Loading Failure
- Prediction Failure
- AI Response Failure
- Network Errors

Every error returns an informative response to the user.

---

# 12. Security

Version 1

- Admin Login
- Password Authentication
- API Validation
- SQL Injection Prevention
- Exception Handling

Future Versions

- JWT Authentication
- HTTPS
- RBAC
- Data Encryption

---

# 13. Scalability

The architecture supports future upgrades such as:

- PostgreSQL
- Docker
- Redis
- Celery
- Kubernetes
- Cloud Deployment
- Microservices
- Multi-store Support

---

# 14. Future Architecture

Future versions may include:

- Mobile Application
- Multi-store Management
- Supplier Portal
- Analytics Engine
- Recommendation Engine
- Real-time Notifications
- Cloud Storage
- CI/CD Pipeline

---

# 15. Conclusion

RetailSense AI follows a modular layered architecture that separates presentation, business logic, data access, machine learning, and AI services into independent components.

This architecture improves maintainability, simplifies testing, supports scalability, and enables future enhancements without major changes to the core system.

---

# Document Approval

| Role | Name | Status |
|------|------|--------|
| Project Owner | Priyanjal Paliwal | ✅ Approved |
| Version | 1.0 | Initial Draft |
| Last Updated | July 2026 | Active |