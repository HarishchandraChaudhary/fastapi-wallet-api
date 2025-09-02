# 💰 FastAPI Wallet Management System

A comprehensive digital wallet REST API built with **FastAPI** that provides user management, wallet balance operations, and transaction tracking with automatic **Swagger UI** documentation.

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Swagger](https://img.shields.io/badge/-Swagger-%23Clojure?style=for-the-badge&logo=swagger&logoColor=white)

---

## 🚀 Features

- ✅ **List Users API** - Fetch all users with their wallet balances
- ✅ **Update Wallet API** - Credit or debit user wallet balances  
- ✅ **Fetch Transactions API** - Get user-specific transaction history
- ✅ **Automatic API Documentation** - Interactive Swagger UI at `/docs`
- ✅ **Input Validation** - Pydantic models with comprehensive error handling
- ✅ **Transaction Logging** - Complete audit trail of all wallet operations
- ✅ **Balance Protection** - Prevents negative wallet balances

---

## 📋 API Endpoints

| Method | Endpoint | Description | Response |
|--------|----------|-------------|----------|
| `GET` | `/users` | List all users with wallet balances | `200 OK` |
| `PUT` | `/users/{user_id}/wallet` | Update user wallet balance | `200 OK` / `404 Not Found` / `400 Bad Request` |
| `GET` | `/users/{user_id}/transactions` | Get user transaction history | `200 OK` / `404 Not Found` |
| `GET` | `/users/{user_id}` | Get specific user details | `200 OK` / `404 Not Found` |
| `GET` | `/health` | Health check endpoint | `200 OK` |

---

## 🛠️ Quick Start

### Prerequisites
- Python 3.7+
- pip package manager

### Installation

1. **Clone the repository : https://github.com/HarishchandraChaudhary/fastapi-wallet-api
