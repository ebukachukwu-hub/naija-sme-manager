
# Naija SME Manager

Naija SME Manager is a business management platform designed to help Nigerian small and medium-sized businesses manage their daily operations, track sales, monitor inventory, record expenses, manage customers, and understand business performance.

## Project Objectives

- Simplify business operations for Nigerian SMEs.
- Provide reliable sales and inventory tracking.
- Help business owners monitor expenses and profitability.
- Generate useful business performance reports.
- Support better data-driven business decisions.

## Technology Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn
- Pytest

## Current Features

### 1. Backend Foundation
- FastAPI application initialized.
- Homepage endpoint implemented.
- Application health-check endpoint implemented.
- Interactive API documentation available.

### 2. Database Foundation
- SQLite database configured.
- SQLAlchemy ORM integrated.
- Database connection tested successfully.

### 3. Database Models

**Businesses**
- Business ID
- Business name
- Email
- Business type
- Creation date

**Products**
- Product ID
- Business ID
- Product name
- SKU
- Selling price
- Cost price
- Stock quantity
- Low-stock threshold
- Active status
- Creation date


## Business Registration API

The platform now supports business registration through a REST API built with FastAPI.

### Features

- Register a business using its name, email and business type.
- Validate submitted information using Pydantic.
- Store business records in SQLite using SQLAlchemy.
- Prevent duplicate business email registrations.
- Return appropriate HTTP status codes for successful and invalid requests.

### API Endpoint

| Method | Endpoint | Description |
|---|---|---|
| POST | `/businesses/` | Register a new business |

### Response Codes

| Status Code | Meaning |
|---|---|
| 201 | Business registered successfully |
| 409 | Business email already exists |
| 422 | Submitted information failed validation |

### Automated Testing

Automated tests are implemented using Pytest and FastAPI TestClient.

Run the tests with:

```powershell
python -m pytest -v
```

Current test coverage includes:

- Successful business registration.
- Duplicate email rejection.
- Invalid email rejection.
- Business name validation.

### Current Project Version

0.3.0


Business and Product models have a one-to-many relationship.

## Project Structure

```text
naija-sme-manager/
│
├── app/
│   ├── models/
│   │   ├── __init__.py
│   │   ├── business.py
│   │   └── product.py
│   │
│   ├── routes/
│   ├── schemas/
│   ├── __init__.py
│   ├── main.py
│   └── database.py
│
├── tests/
├── docs/
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd naija-sme-manager
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
uvicorn app.main:app --reload
```

## API Documentation

After starting the application, visit:

- Homepage: http://127.0.0.1:8000/
- Health Check: http://127.0.0.1:8000/health
- Database Health: http://127.0.0.1:8000/health/database
- Interactive API Documentation: http://127.0.0.1:8000/docs

## Development Roadmap

- [x] Project initialization
- [x] FastAPI backend setup
- [x] SQLite database configuration
- [x] SQLAlchemy integration
- [x] Business database model
- [x] Product database model
- [ ] Business registration API
- [ ] Product management API
- [ ] Sales management
- [ ] Inventory management
- [ ] Expense tracking
- [ ] Customer management
- [ ] Business analytics dashboard
- [ ] Authentication and authorization
- [ ] Testing and deployment

## Project Status

Currently under active development.

## Author

Kanikwu Enoch Echezonachukwu
