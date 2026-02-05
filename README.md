# Exam Proficiency Platform

A modular starter implementation of an adaptive, gamified exam preparation platform.

## Modules

- `backend/` – Python backend module for auth, quizzes, adaptive progression, admin management, and subscriptions.
- `services/ai-gemini/` – Gemini integration service abstraction for question generation/explanations.
- `frontend/` – React + Vite client starter for authentication and quiz workflow.
- `database/` – SQL schema and seed data to bootstrap domains/courses/topics.

## Quick Start

### 1) Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
```

Run tests:

```bash
pytest
```

### 2) AI Service

```bash
cd services/ai-gemini
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m app.main
```

Run tests:

```bash
pytest
```

### 3) Frontend

```bash
cd frontend
npm install
npm run dev
```

Run tests:

```bash
npm run test
```


### 4) Run all tests with one script

```bash
./scripts/test-all.sh
```

Useful options:

```bash
./scripts/test-all.sh --skip-install
./scripts/test-all.sh --skip-frontend
```

## Environment Variables

### Backend

- `JWT_SECRET` (required in production)
- `AI_SERVICE_URL` (default: `http://localhost:8010`)

### AI Service

- `GEMINI_API_KEY` (optional in dev; fallback mock used when missing)

## Implemented capabilities

- Secure register/login with salted password hashing and signed access tokens.
- Domain/course/topic catalog (initial: NEET, JEE, Cybersecurity).
- Competency-based adaptive quiz progression (difficulty increases/decreases by performance).
- Gamification primitives (levels, progress %, reward points).
- Detailed answer explanations (rule-based + AI service integration path).
- Admin endpoints for managing domains/courses/topics/questions.
- Subscription tiers (`free`, `paid`) with guardrails.
- Extensible data model designed to add domains without code changes.

## Next Steps

- Persist data via PostgreSQL + Alembic migrations.
- Add role-based authorization middleware.
- Expand frontend UX and analytics.
- Add async event pipeline for reward issuance and recommendation updates.
