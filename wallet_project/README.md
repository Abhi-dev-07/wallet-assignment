# Wallet API Assignment – AMRR TechSols

## 🚀 Project Overview
This project is a simple wallet management system built with **Django** and **Django REST Framework (DRF)**.  
It allows:
- Listing all users with wallet balances
- Updating user wallet balance (credit/debit)
- Viewing wallet transaction history
- Swagger API documentation

---

## ⚙️ Tech Stack
- Python 3.12
- Django 4.x
- Django REST Framework
- drf-yasg (Swagger UI)

---

## 📌 Features
1. **List Users API**
   - `GET /api/users/`
   - Fetch all users with wallet balances.

2. **Update Wallet API**
   - `POST /api/wallets/<user_id>/update/`
   - Request Body:
     ```json
     {
       "operation": "add",      // "add" for credit, "subtract" for debit
       "amount": 500,
       "remarks": "bonus"
     }
     ```
   - Updates balance & creates a transaction record.

3. **Fetch Transactions API**
   - `GET /api/users/<user_id>/transactions/`
   - Returns all wallet transactions for the user.

4. **API Documentation**
   - Swagger UI: `/swagger/`
   - Redoc UI: `/redoc/`

---

## 🛠 Setup Instructions

1. Clone the repo:
   ```bash
   git clone https://github.com/<your-username>/wallet-assignment.git
   cd wallet-assignment


python -m venv venv
source venv/bin/activate   # On Mac/Linux
venv\Scripts\activate      # On Windows

Access APIs:

Swagger: http://127.0.0.1:8000/swagger/

Redoc: http://127.0.0.1:8000/redoc/