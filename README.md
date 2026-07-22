# 🛒 RetailSense AI

> **AI-Powered Retail Intelligence Platform for Smart Inventory & Customer Management**

<p align="center">

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-AI-black?style=for-the-badge)

</p>

---

# 📖 Overview

RetailSense AI is an **AI-powered Retail Intelligence Platform** designed to help small and medium retail businesses make smarter decisions using **Machine Learning**, **Artificial Intelligence**, and **Data Analytics**.

Instead of simply recording sales or inventory, RetailSense AI provides intelligent insights by predicting inventory demand, analyzing customer payment behavior, and generating AI-powered business recommendations.

The platform combines **FastAPI**, **Streamlit**, **SQLite**, **Scikit-learn**, and **Ollama** to deliver a modern end-to-end Machine Learning application.

---

# 🎯 Problem Statement

Many retail businesses still rely on manual inventory tracking and handwritten customer credit records.

This leads to:

- 📉 Stock shortages
- 📦 Overstocking
- 💳 Poor credit management
- 📊 Lack of business insights
- 🤖 No intelligent decision support

RetailSense AI addresses these challenges by using data-driven intelligence.

---

# 🚀 Features

## 📦 Inventory Management

- Add Products
- Update Products
- Delete Products
- Search Products
- Stock Monitoring
- Low Stock Detection

---

## 👥 Customer Management

- Customer Registration
- Customer Information
- Purchase History
- Credit (Udhar) Tracking
- Payment History

---

## 🤖 Machine Learning

- Inventory Demand Prediction
- Customer Payment Risk Prediction
- Feature Engineering
- Model Evaluation
- Weekly Model Retraining

---

## 📊 Dashboard

- Inventory Overview
- Customer Statistics
- Low Stock Products
- Pending Credit
- Prediction Summary
- Business Insights

---

## 🧠 AI Assistant

Powered by **Ollama**

- Explain Predictions
- Business Recommendations
- Inventory Insights
- Customer Analysis
- Natural Language Responses

---

# 🏗️ System Architecture

```text
                 Store Owner
                      │
                      ▼
         Streamlit Frontend
                      │
              REST API Calls
                      │
                      ▼
             FastAPI Backend
                      │
      ┌───────────────┼────────────────┐
      ▼               ▼                ▼
 SQLite Database   ML Models      Ollama AI
      │               │                │
      └───────────────┼────────────────┘
                      ▼
             Prediction Results
                      │
                      ▼
                 Dashboard
```

---

# 🛠️ Technology Stack

| Layer | Technology |
|--------|------------|
| Frontend | Streamlit |
| Backend | FastAPI |
| Programming Language | Python |
| Database | SQLite |
| ORM | SQLAlchemy |
| Machine Learning | Scikit-learn |
| Data Analysis | Pandas, NumPy |
| Visualization | Plotly |
| AI Assistant | Ollama |
| Version Control | Git & GitHub |
| IDE | Visual Studio Code |

---

# 📂 Project Structure

```text
RetailSense-AI/
│
├── backend/
├── frontend/
├── training/
├── datasets/
├── deployment/
├── docs/
├── diagrams/
├── scripts/
├── notebooks/
├── logs/
├── tests/
├── config/
│
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

---

# 🔄 Machine Learning Workflow

```text
Data Collection
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Model Training
      │
      ▼
Model Evaluation
      │
      ▼
Model Deployment
      │
      ▼
Prediction
      │
      ▼
AI Explanation
      │
      ▼
Dashboard
```

---

# 📡 REST API Modules

| Module | Description |
|---------|-------------|
| Authentication | Login & Security |
| Products | Product Management |
| Inventory | Stock Management |
| Customers | Customer Management |
| Udhar | Credit Management |
| Prediction | ML Prediction |
| Dashboard | Business Analytics |
| AI Assistant | Ollama Integration |

---

# 📊 Machine Learning Models

## Inventory Prediction

**Type**

Regression

**Possible Algorithms**

- Linear Regression
- Random Forest Regressor
- XGBoost (Future)

---

## Customer Payment Risk

**Type**

Classification

**Possible Algorithms**

- Logistic Regression
- Random Forest Classifier
- XGBoost (Future)

---

# 📅 Development Roadmap

## Phase 1 ✅

- Requirement Analysis
- Project Vision
- SRS
- Architecture
- Database Design
- API Design
- ML Design
- UI Wireframes

---

## Phase 2 🚧

- Backend Development
- Database Implementation
- REST APIs
- Authentication

---

## Phase 3

- Streamlit Dashboard
- ML Integration
- AI Assistant

---

## Phase 4

- Testing
- Docker
- Deployment
- Cloud Hosting

---

# 🔮 Future Scope

- Sales Forecasting
- Dynamic Pricing
- Barcode Scanner
- Invoice OCR
- WhatsApp Notifications
- Mobile Application
- Multi-store Support
- Cloud Deployment
- Kubernetes
- PostgreSQL
- Redis
- Recommendation Engine

---

# 🤝 Contributing

Contributions, suggestions, and feedback are welcome.

If you would like to improve RetailSense AI:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

---

# 📄 License

This project is licensed under the **MIT License**.

---

# 👨‍💻 Author

**Priyanjal Paliwal**

**B.Tech - Information Technology (Artificial Intelligence & Robotics)**

**Machine Learning & AI Enthusiast**

---

# ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates future improvements.