# Support CRM - Ticket Management System

A simple full-stack **Support CRM Web Application** built using **FastAPI**, **SQLite**, and **HTML + Tailwind CSS**.

This project allows support teams to create, manage, search, and update customer support tickets through a clean dashboard UI.

---

# Features

## Ticket Management
- Create new support tickets
- View all tickets in dashboard
- Search tickets by:
  - Customer Name
  - Customer Email
  - Ticket ID
- View ticket details
- Update ticket status:
  - Open
  - In Progress
  - Closed

---

# Tech Stack

## Backend
- Python
- FastAPI
- SQLAlchemy ORM
- SQLite Database

## Frontend
- HTML
- Tailwind CSS
- Vanilla JavaScript

## Deployment
- Railway.app

---

# Project Structure

```bash
support-crm/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   │
│   ├── templates/
│   │   ├── index.html
│   │   ├── create.html
│   │   └── detail.html
│   │
│   └── static/
│       └── app.js
│
├── requirements.txt
├── railway.json
├── support_crm.db
└── README.md
```

---

# Database Design

### tickets table

| Column | Type | Description |
|--------|------|-------------|
| id | Integer (PK) | Auto increment primary key |
| ticket_id | String | Unique ticket ID (e.g. TKT-001) |
| customer_name | Text | Customer full name |
| customer_email | Text | Customer email |
| subject | Text | Ticket subject |
| description | Text | Issue description |
| status | Text | Open / In Progress / Closed |
| created_at | Timestamp | Ticket created time |
| updated_at | Timestamp | Last updated time |

---

# Local Setup Guide

## Step 1: Install Python

Download and install Python:

https://python.org

---

## Step 2: Clone repository

```bash
git clone https://github.com/yourusername/support-crm.git
cd support-crm
```

---

## Step 3: Create virtual environment

```bash
python -m venv venv
```

---

## Step 4: Activate virtual environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

## Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

---

## Step 6: Run the application

```bash
uvicorn app.main:app --reload
```

---

## Step 7: Open browser

```bash
http://127.0.0.1:8000
```

---

# API Endpoints

## Page Routes

| Method | Route | Description |
|--------|-------|-------------|
| GET | / | Dashboard |
| GET | /create | Create new ticket |
| GET | /detail/{ticket_id} | Ticket details |

---

## API Routes

| Method | Route | Description |
|--------|-------|-------------|
| POST | /api/tickets | Create ticket |
| GET | /api/tickets | Get all tickets |
| GET | /api/tickets/{ticket_id} | Get single ticket |
| PUT | /api/tickets/{ticket_id} | Update ticket |

---

# Railway Deployment

## 1. Create requirements.txt

```txt
fastapi
uvicorn
sqlalchemy
jinja2
python-multipart
```

---

## 2. Create railway.json

```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "uvicorn app.main:app --host 0.0.0.0 --port $PORT",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

---

## 3. Push code to GitHub

```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin your_repo_url
git push -u origin main
```

---

## 4. Deploy on Railway

1. Login to Railway  
2. Click **New Project**
3. Select **Deploy from GitHub Repo**
4. Choose your repository
5. Railway automatically deploys

---

# Future Improvements

- Delete ticket feature
- Ticket priority levels
- User authentication
- Admin dashboard
- PostgreSQL database
- Email notifications
- File attachments

---

# Author

Built as a beginner full-stack project using FastAPI and Tailwind CSS.
