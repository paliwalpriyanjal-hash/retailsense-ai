# 📘 API Design

# RetailSense AI

### AI-Powered Retail Intelligence Platform

| **Attribute** | **Details** |
|--------------|-------------|
| **Version** | 1.0 |
| **Document Type** | API Design |
| **Prepared By** | Priyanjal Paliwal |
| **Date** | July 2026 |
| **Status** | Draft |

---

# Table of Contents

1. Introduction
2. API Architecture
3. Authentication APIs
4. Product APIs
5. Inventory APIs
6. Customer APIs
7. Udhar APIs
8. Prediction APIs
9. Dashboard APIs
10. AI Assistant APIs
11. Response Format
12. Error Codes

---

# 1. Introduction

RetailSense AI follows a RESTful API architecture using FastAPI.

The frontend communicates only with the backend through REST APIs.

---

# 2. API Architecture

```
Streamlit

↓

REST API

↓

FastAPI

↓

Database / ML / Ollama
```

---

# 3. Authentication APIs

## Login

POST

```
/api/v1/auth/login
```

Request

```json
{
  "username":"admin",
  "password":"******"
}
```

Response

```json
{
  "status":"success",
  "token":"jwt-token"
}
```

---

# 4. Product APIs

| Method | Endpoint | Description |
|----------|------------------------|---------------------|
| GET | /api/v1/products | Get all products |
| GET | /api/v1/products/{id} | Get product |
| POST | /api/v1/products | Add product |
| PUT | /api/v1/products/{id} | Update product |
| DELETE | /api/v1/products/{id} | Delete product |

---

# 5. Inventory APIs

| Method | Endpoint |
|----------|---------------------------|
| GET | /api/v1/inventory |
| POST | /api/v1/inventory |
| PUT | /api/v1/inventory/{id} |
| DELETE | /api/v1/inventory/{id} |

---

# 6. Customer APIs

| Method | Endpoint |
|----------|---------------------------|
| GET | /api/v1/customers |
| POST | /api/v1/customers |
| PUT | /api/v1/customers/{id} |
| DELETE | /api/v1/customers/{id} |

---

# 7. Udhar APIs

| Method | Endpoint |
|----------|---------------------------|
| GET | /api/v1/udhar |
| POST | /api/v1/udhar |
| PUT | /api/v1/udhar/{id} |

---

# 8. Prediction APIs

## Inventory Prediction

POST

```
/api/v1/predict/inventory
```

---

## Customer Risk Prediction

POST

```
/api/v1/predict/payment-risk
```

---

# 9. Dashboard APIs

GET

```
/api/v1/dashboard
```

Returns

- KPIs
- Inventory Summary
- Customer Summary
- Prediction Summary

---

# 10. AI Assistant API

POST

```
/api/v1/ai/chat
```

Request

```json
{
    "question":"Why is Maggi demand increasing?"
}
```

---

# 11. Standard Response Format

```json
{
   "success":true,
   "message":"Request Successful",
   "data":{}
}
```

---

# 12. Error Codes

| Code | Meaning |
|-------|---------|
| 200 | Success |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 404 | Not Found |
| 500 | Internal Server Error |

---

# Conclusion

RetailSense AI exposes modular REST APIs that separate frontend and backend responsibilities, making the application scalable and maintainable.

---

# Document Approval

| Role | Name | Status |
|------|------|--------|
| Project Owner | Priyanjal Paliwal | ✅ Approved |