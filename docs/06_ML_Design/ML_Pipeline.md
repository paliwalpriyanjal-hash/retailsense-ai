# 📘 Machine Learning Pipeline

# RetailSense AI

### AI-Powered Retail Intelligence Platform

---

# Table of Contents

1. Introduction
2. ML Workflow
3. Dataset
4. Data Preprocessing
5. Feature Engineering
6. Model Training
7. Model Evaluation
8. Model Deployment
9. Prediction Flow
10. Weekly Retraining

---

# 1. Introduction

RetailSense AI uses Machine Learning to support inventory prediction and customer payment risk analysis.

---

# 2. ML Workflow

```
Collect Data

↓

Data Cleaning

↓

Feature Engineering

↓

Train Model

↓

Evaluate Model

↓

Save Model

↓

Prediction

↓

Weekly Retraining
```

---

# 3. Dataset

Version 1 uses

- Inventory Data
- Customer Data
- Historical Sales
- Payment History

---

# 4. Data Preprocessing

- Remove Missing Values
- Remove Duplicates
- Handle Outliers
- Data Encoding
- Feature Scaling

---

# 5. Feature Engineering

Inventory Model

- Product
- Category
- Current Stock
- Season

Customer Model

- Credit Amount
- Payment Delay
- Purchase Frequency

---

# 6. Model Training

Inventory

- Random Forest Regressor

Customer Risk

- Logistic Regression

Future

- XGBoost
- LightGBM

---

# 7. Evaluation

Regression

- MAE
- RMSE
- R² Score

Classification

- Accuracy
- Precision
- Recall
- F1 Score
- ROC AUC

---

# 8. Model Deployment

Saved Models

```
inventory_model.pkl

payment_risk_model.pkl
```

---

# 9. Prediction Flow

```
Input

↓

Preprocessing

↓

Feature Engineering

↓

Model

↓

Prediction

↓

Ollama Explanation
```

---

# 10. Weekly Retraining

Every Sunday

↓

Load Latest Dataset

↓

Train New Model

↓

Compare Accuracy

↓

Replace if Better

↓

Store Training Log

---

# Conclusion

RetailSense AI follows a complete Machine Learning lifecycle from data collection to prediction and scheduled retraining.

---

# Document Approval

| Role | Name | Status |
|------|------|--------|
| Project Owner | Priyanjal Paliwal | ✅ Approved |