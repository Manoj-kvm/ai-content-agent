# AI Content Creation Agent

An AI-powered SaaS platform for generating professional content (SEO blogs,
social posts, marketing copy, emails, scripts, and more) using Google Gemini.

> ⚠️ **Security note:** This repo is built with placeholder secrets in
> `.env.example` files. Never commit a real `.env`. If credentials were ever
> shared or exposed, rotate them immediately (database password, Gemini API
> key, OAuth client secret) before deploying.

## Tech Stack

**Frontend:** React 19 (Vite), Tailwind CSS, React Router, Axios, React Hook
Form + Zod, Framer Motion, TanStack Query, Recharts, Lucide Icons

**Backend:** FastAPI, Python 3.12+, SQLAlchemy 2.0, Alembic, Pydantic v2,
JWT + OAuth2, Passlib (bcrypt), python-jose

**Database:** PostgreSQL (Neon)

**AI:** Google Gemini API

**Deployment:** Cloudflare Pages (frontend) · Render (backend) · Neon (DB)

## Project Structure

```
ai-content-agent/
├── backend/
│   ├── app/
│   │   ├── api/v1/        # versioned route handlers
│   │   ├── core/          # config, security, constants
│   │   ├── models/        # SQLAlchemy models
│   │   ├── schemas/       # Pydantic schemas
│   │   ├── crud/          # DB access layer
│   │   ├── services/      # business logic (Gemini, email, etc.)
│   │   ├── middleware/    # rate limiting, logging, exceptions
│   │   ├── database/      # session/engine setup
│   │   ├── utils/         # helpers
│   │   ├── auth/          # auth logic (JWT, OAuth, password hashing)
│   │   └── main.py        # FastAPI app factory
│   ├── alembic/           # DB migrations
│   ├── tests/             # pytest suite
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/    # reusable UI components
│   │   ├── pages/         # route-level pages
│   │   ├── layouts/       # shared layouts (dashboard shell, auth shell)
│   │   ├── hooks/         # custom React hooks
│   │   ├── context/       # React context providers
│   │   ├── services/      # API client layer (Axios)
│   │   ├── utils/         # helpers
│   │   ├── assets/
│   │   ├── routes/        # route definitions
│   │   └── types/         # shared JS types/JSDoc typedefs
│   ├── package.json
│   └── .env.example
├── .github/workflows/     # CI/CD
├── docs/                  # architecture, ER diagram, API docs
└── docker-compose.yml     # (Phase 8)
```

## Build Phases

This project is being generated incrementally:

- [x] **Phase 1** — Project setup (this phase)
- [ ] Phase 2 — Backend core (DB models, schemas, CRUD scaffolding)
- [ ] Phase 3 — Authentication (JWT, refresh tokens, Google OAuth, email verification)
- [ ] Phase 4 — Database (Alembic migrations, seed data)
- [ ] Phase 5 — Frontend (routing, layouts, auth pages)
- [ ] Phase 6 — Dashboard (content management, charts, admin panel)
- [ ] Phase 7 — AI Integration (Gemini content generation, tone/length/language controls)
- [ ] Phase 8 — Deployment (Docker, Render, Cloudflare Pages, CI/CD)

## Local Setup (Phase 1)

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then fill in your own secrets
uvicorn app.main:app --reload
```

Visit `http://localhost:8000/api/docs` for the (currently minimal) OpenAPI docs
and `http://localhost:8000/health` for a health check.

### Frontend

```bash
cd frontend
npm install
cp .env.example .env             # then fill in your own values
npm run dev
```

Visit `http://localhost:5173`.

## License

Proprietary — all rights reserved (update as appropriate for your project).
