# Smart Supply Chain & Inventory Intelligence System

## #1 Project Overview
This production-style full-stack project solves inventory management, supplier coordination, order processing, and stock forecasting.

## #2 Architecture
- Backend: Flask + SQLAlchemy + JWT + Swagger
- Frontend: React SPA + Axios + role-based routing
- Database: PostgreSQL with indexed columns and relational schema
- Deployment: Docker + Docker Compose

## #3 Folder Structure
```text
backend/
  app/
    config/
    models/
    routes/
    services/
    utils/
  tests/
  Dockerfile
  requirements.txt
  run.py
frontend/
  public/
  src/
    api/
    components/
    context/
    pages/
  Dockerfile
  nginx.conf
docker-compose.yml
.env.example
README.md
```

## #4 Business Rules Implemented
1. Inventory auto-decrements when orders are created/updated to pending/completed.
2. Inventory auto-restocks when orders are canceled or moved to non-effective status.
3. Low-stock alerts are generated when quantity < min_threshold.
4. Logs capture critical user and business actions for auditing.
5. Dashboard supports filtered aggregate stats.
6. AI-like forecast endpoint returns reorder suggestions from average order quantity.

## #5 Backend API Modules
- `auth`: signup/login with JWT
- `users`: admin-only user CRUD
- `products`: admin product/inventory CRUD + low stock
- `suppliers`: admin supplier CRUD
- `orders`: staff/admin order lifecycle and stock mutation
- `logs`: admin-only audit trail
- `dashboard`: stats + forecasting

Swagger UI can be accessed at backend root docs route provided by Flasgger.

## #5.1 Backend-first implementation flow (as requested)
1. Start with backend models and relationships.
2. Implement service layer business rules (especially `order_service.py` stock mutations).
3. Expose routes with JWT + role checks.
4. Verify with tests in `backend/tests/test_order.py`.
5. After backend is stable, wire frontend pages to API endpoints.

## #6 Run with Docker
```bash
cp .env.example .env
docker-compose up --build
```

Services:
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000
- PostgreSQL: localhost:5432

## #7 Database Access (pgAdmin / DBeaver)
Use these values from `.env`:
- Host: `localhost`
- Port: `5432`
- DB: `supply_chain_db`
- User: `postgres`
- Password: `postgres`

## #8 API Testing with Postman
1. Signup: `POST /api/auth/signup`
2. Login: `POST /api/auth/login`
3. Copy JWT token and set `Authorization: Bearer <token>`
4. Test product, supplier, order, dashboard, and log endpoints.

## #9 Local Backend Test
```bash
cd backend
pip install -r requirements.txt
pytest
```
