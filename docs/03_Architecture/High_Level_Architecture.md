# 📘 High-Level Architecture

# RetailSense AI

### AI-Powered Retail Intelligence Platform

| **Attribute** | **Details** |
|--------------|-------------|
| **Version** | 1.0 |
| **Document Type** | High-Level Architecture |
| **Prepared By** | Priyanjal Paliwal |
| **Date** | July 2026 |
| **Status** | Draft |

---

# Table of Contents

1. Introduction
2. Architecture Goals
3. System Overview
4. High-Level Architecture Diagram
5. System Components
6. Component Responsibilities
7. Data Flow
8. Design Principles
9. Advantages
10. Future Enhancements
11. Conclusion

---

# 1. Introduction

The High-Level Architecture document provides an overview of the RetailSense AI system. It describes the major components of the application and illustrates how they interact with each other.

The architecture is designed using a modular approach to improve maintainability, scalability, and future extensibility.

---

# 2. Architecture Goals

The primary goals of the architecture are:

- Build a modular system
- Separate frontend and backend
- Enable Machine Learning integration
- Support AI-powered explanations
- Provide scalable backend services
- Simplify deployment
- Improve maintainability

---

# 3. System Overview

RetailSense AI consists of the following major components:

- User Interface
- Backend API
- Database
- Machine Learning Engine
- AI Assistant

The user interacts with the Streamlit frontend, which communicates with the FastAPI backend. The backend processes requests, interacts with the database, performs predictions using Machine Learning models, and generates explanations using Ollama.

---

# 4. High-Level Architecture Diagram

```text
                    +--------------------------------+
                    |        Store Owner             |
                    +---------------+----------------+
                                    |
                                    |
                                    ▼
                    +--------------------------------+
                    |      Streamlit Frontend        |
                    |--------------------------------|
                    | Dashboard                      |
                    | Product Management             |
                    | Inventory Management           |
                    | Customer Management            |
                    | Prediction Interface           |
                    | Reports                        |
                    +---------------+----------------+
                                    |
                             REST API Requests
                                    |
                                    ▼
                    +--------------------------------+
                    |        FastAPI Backend         |
                    |--------------------------------|
                    | Authentication                |
                    | Business Logic                |
                    | Validation                    |
                    | Prediction Service            |
                    | AI Service                    |
                    +---------------+----------------+
                                    |
          +-------------------------+-------------------------+
          |                         |                         |
          ▼                         ▼                         ▼
+------------------+     +------------------+     +----------------------+
| SQLite Database  |     | Machine Learning |     |   Ollama AI Engine   |
|------------------|     |------------------|     |----------------------|
| Products         |     | Inventory Model  |     | Prediction Explain   |
| Customers        |     | Payment Model    |     | Business Insights    |
| Inventory        |     | Feature Engine   |     | Recommendations      |
| Udhar            |     | Model Registry   |     | Natural Language     |
| Predictions      |     +------------------+     +----------------------+
| Training Logs    |
+------------------+
```

---

# 5. System Components

## 5.1 Presentation Layer

Technology

- Streamlit

Responsibilities

- Dashboard
- Product Management
- Customer Management
- Inventory Management
- Prediction Forms
- Reports
- AI Assistant Interface

---

## 5.2 Backend Layer

Technology

- FastAPI

Responsibilities

- API Endpoints
- Authentication
- Business Logic
- Validation
- Database Communication
- ML Integration
- AI Integration

---

## 5.3 Database Layer

Technology

- SQLite (Version 1)

Future

- PostgreSQL

Stores

- Products
- Customers
- Inventory
- Udhar Records
- Prediction History
- Training Logs

---

## 5.4 Machine Learning Layer

Technology

- Scikit-learn

Responsibilities

- Data Preprocessing
- Feature Engineering
- Model Loading
- Prediction
- Model Evaluation
- Weekly Retraining

---

## 5.5 AI Assistant Layer

Technology

- Ollama

Responsibilities

- Explain Predictions
- Business Insights
- Customer Analysis
- Inventory Recommendations
- Natural Language Responses

---

# 6. Component Responsibilities

| Component | Responsibility |
|-----------|----------------|
| Streamlit | User Interface |
| FastAPI | Business Logic |
| SQLite | Data Storage |
| Machine Learning | Predictions |
| Ollama | AI Explanations |

---

# 7. Data Flow

The following sequence describes how a prediction request is processed.

```
Store Owner

↓

Opens Dashboard

↓

Enters Product Details

↓

Clicks Predict

↓

Streamlit sends REST API request

↓

FastAPI validates request

↓

Retrieve required data

↓

Machine Learning generates prediction

↓

Prediction saved in database

↓

Ollama generates explanation

↓

FastAPI returns response

↓

Dashboard displays result
```

---

# 8. Design Principles

RetailSense AI follows the following software engineering principles:

- Separation of Concerns
- Layered Architecture
- Modular Design
- Reusability
- Scalability
- Maintainability
- Security by Design
- Loose Coupling
- High Cohesion

---

# 9. Advantages

The architecture provides:

- Easy maintenance
- Independent frontend and backend
- Easy ML model replacement
- Scalable deployment
- Clean code organization
- Faster development
- Easier testing
- Future cloud migration support

---

# 10. Future Enhancements

Future architecture upgrades may include:

- PostgreSQL
- Redis Cache
- Docker Containers
- Kubernetes
- CI/CD Pipeline
- AWS Deployment
- Azure Deployment
- Google Cloud Deployment
- Multi-store Architecture
- Microservices

---

# 11. Conclusion

The High-Level Architecture of RetailSense AI provides a scalable and modular foundation for building an intelligent retail management platform. By separating the presentation, business logic, data management, machine learning, and AI explanation layers, the system remains easy to maintain, extend, and deploy.

This architecture supports both the current Version 1 implementation and future enhancements such as cloud deployment, multi-store support, and advanced analytics.

---

# Document Approval

| Role | Name | Status |
|------|------|--------|
| Project Owner | Priyanjal Paliwal | ✅ Approved |
| Version | 1.0 | Initial Draft |
| Last Updated | July 2026 | Active |