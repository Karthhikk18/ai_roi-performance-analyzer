# AI ROI Performance Analyzer

AI ROI Performance Analyzer is a full-stack application for recording AI-related cost and benefit estimates and calculating return on investment (ROI). The repository contains a FastAPI backend with SQLAlchemy models and a React/Vite frontend with dashboard and chart components.

> **Project status:** Early-stage implementation. The current backend exposes health and prediction APIs. The repository does not yet demonstrate a complete production monitoring system for cost savings, time reduction, model accuracy drift, or automated performance alerts.

## Current backend capabilities

- FastAPI application with versioned API routes.
- Health endpoint at `GET /api/v1/health`.
- Prediction creation at `POST /api/v1/predictions/`.
- ROI calculation using the submitted cost and benefit values.
- SQLAlchemy persistence using SQLite by default.

## Architecture

```mermaid
flowchart LR
    UI[React + Vite Frontend] --> API[FastAPI Backend]
    API --> Routes[Versioned API Routes]
    Routes --> Service[Prediction Service]
    Service --> ORM[SQLAlchemy Models]
    ORM --> DB[(SQLite)]
```

## Technology stack

- **Backend:** Python, FastAPI, SQLAlchemy
- **Frontend:** React, Vite, JavaScript
- **Visualization:** Chart.js, Recharts
- **Persistence:** SQLite (current default configuration)

## Run locally

### Backend

From the repository root:

```bash
cd backend
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install the backend dependencies from the project's dependency file, then start the API:

```bash
uvicorn app.main:app --reload
```

The interactive API documentation is available at `/docs` while the server is running.

### Frontend

In a second terminal:

```bash
cd frontend
npm ci
npm run dev
```

Build the frontend with:

```bash
npm run build
```

## API overview

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/v1/health` | Health check |
| `POST` | `/api/v1/predictions/` | Create a prediction and calculate ROI |
| `GET` | `/api/v1/predictions/` | List saved predictions |

Example prediction request:

```json
{
  "model_id": 1,
  "cost": 100.0,
  "benefit": 150.0
}
```

The ROI formula is:

```
ROI (%) = ((benefit - cost) / cost) * 100
```

A positive value indicates the submitted benefit exceeds cost; a negative value indicates the reverse. This is a calculation on submitted values, not an independently verified business outcome.

## Engineering priorities

- Add automated backend and frontend tests.
- Move database configuration to environment variables.
- Add migrations and validation for model references.
- Implement historical outcome tracking before claiming accuracy-drift monitoring.
- Add alerting only after a measurable baseline and threshold model exist.
- Document deployment and CORS configuration for the actual hosting environment.

## License

No license file is currently present in this repository. Unless a license is added, standard copyright restrictions apply.
