# 📘 High-Level Architecture

# RetailSense AI

### AI-Powered Retail Intelligence Platform

| **Attribute** | **Details** |
|--------------|-------------|
| **Version** | 1.0 |
| **Document Type** | High-Level Architecture |
| **Prepared By** | Priyanjal Paliwal |
| **Date** | July 2026 |

---

# 1. Purpose

This document describes the overall architecture of the RetailSense AI platform.

It explains how the major components of the system communicate with each other and how data flows throughout the application.

---

# 2. High-Level System Overview

RetailSense AI follows a modular architecture.

The system consists of five primary layers:

- Presentation Layer
- Backend Layer
- Database Layer
- Machine Learning Layer
- AI Assistant Layer

---

# 3. System Architecture

```text
                    +------------------------+
                    |     Store Owner        |
                    +-----------+------------+
                                |
                                |
                                v
                    +------------------------+
                    | Streamlit Frontend     |
                    +-----------+------------+
                                |
                       REST API Requests
                                |
                                v
                    +------------------------+
                    |    FastAPI Backend     |
                    +-----------+------------+
                                |
        +-----------------------+-----------------------+
        |                       |                       |
        |                       |                       |
        v                       v                       v
+----------------+      +----------------+      +----------------+
| SQLite DB      |      | ML Inference   |      | Ollama AI      |
|                |      | (Scikit-learn) |      | Assistant       |
+----------------+      +----------------+      +----------------+
        |                       |                       |
        +-----------+-----------+-----------+-----------+
                    |
                    v
          Response Returned to User
```

---

# 4. Architecture Layers

## 4.1 Presentation Layer

Technology

- Streamlit

Responsibilities

- User Login
- Dashboard
- Product Management
- Customer Management
- Inventory Management
- Prediction Interface
- Reports

---

## 4.2 Backend Layer

Technology

- FastAPI

Responsibilities

- Business Logic
- API Endpoints
- Authentication
- Validation
- Database Operations
- ML Integration

---

## 4.3 Database Layer

Technology

- SQLite (Version 1)

Future

- PostgreSQL

Stores

- Products
- Inventory
- Customers
- Udhar
- Prediction History
- Training Logs

---

## 4.4 Machine Learning Layer

Technology

- Scikit-learn

Models

- Inventory Demand Prediction
- Customer Payment Risk Prediction

Responsibilities

- Feature Engineering
- Prediction
- Model Loading
- Model Evaluation

---

## 4.5 AI Assistant Layer

Technology

- Ollama

Responsibilities

- Explain Predictions
- Business Recommendations
- Inventory Insights
- Customer Risk Explanation

---

# 5. Data Flow

Step 1

Store Owner enters product information.

↓

Step 2

Frontend sends request to FastAPI.

↓

Step 3

FastAPI validates request.

↓

Step 4

Database stores data.

↓

Step 5

ML model generates prediction.

↓

Step 6

Ollama explains prediction.

↓

Step 7

Response displayed on Dashboard.

---

# 6. Major Components

## Frontend

- Dashboard
- Inventory
- Products
- Customers
- Prediction
- Reports

---

## Backend

- API
- Services
- Authentication
- Validation
- Scheduler

---

## Database

- SQLite

---

## Machine Learning

- Inventory Model
- Payment Risk Model

---

## AI Assistant

- Ollama

---

# 7. Advantages of this Architecture

- Modular
- Scalable
- Easy to Maintain
- Easy to Test
- Supports Future Expansion
- Independent ML Pipeline
- Clean Separation of Responsibilities

---

# 8. Future Improvements

- PostgreSQL
- Docker
- Kubernetes
- Redis Cache
- Celery Background Tasks
- Cloud Deployment
- Multi-store Support
- Role-Based Access Control

---

# 9. Conclusion

The High-Level Architecture of RetailSense AI follows a modular and scalable design. Each layer has a well-defined responsibility, enabling future expansion while keeping the application maintainable and easy to develop.

---

# Document Approval

| Role | Name | Status |
|------|------|--------|
| Project Owner | Priyanjal Paliwal | ✅ Approved |
| Version | 1.0 | Initial Draft |
| Last Updated | July 2026 | Active |