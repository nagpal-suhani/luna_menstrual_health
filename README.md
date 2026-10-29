<div align="center">

# 🌙 Luna
### AI Women's Health Companion

*Personalised menstrual health tracking powered by machine learning*

[![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104-009688?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.1-EE4C2C?style=flat-square&logo=pytorch)](https://pytorch.org)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=flat-square&logo=docker)](https://docker.com)
[![MLflow](https://img.shields.io/badge/MLflow-Tracking-0194E2?style=flat-square&logo=mlflow)](https://mlflow.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

[Features](#features) · [Architecture](#architecture) · [Getting Started](#getting-started) · [ML Models](#ml-models) · [API Reference](#api-reference) · [Roadmap](#roadmap)

</div>

---

## What is Luna?

Luna is a full-stack AI-powered women's health platform that goes beyond basic period tracking. Instead of treating every user identically, Luna learns your personal cycle patterns and delivers genuinely personalised health guidance — for nutrition, exercise, sleep, and mental wellbeing — based on where you are in your hormonal cycle right now.

**The problem Luna solves:** Most period trackers are digital calendars. They record dates and show generic tips. They do not adapt to your symptoms, learn your personal patterns, or flag health concerns proactively. Luna does all three.

---

## Features

### Core
- **Cycle prediction** — LSTM sequence model trained on your personal cycle history predicts your next period with a ±2 day confidence window, not a fixed 28-day assumption
- **Phase detection** — Random Forest classifier maps your daily symptom logs to your current hormonal phase (menstrual / follicular / ovulatory / luteal) with confidence scores
- **Phase-aware recommendations** — Evidence-backed nutrition, exercise, sleep, and mental health tips that change automatically as your phase changes
- **Anomaly detection** — Isolation Forest flags statistically irregular cycles and unusual symptom pattern shifts with non-alarmist, actionable prompts
- **Health Q&A chatbot** — RAG-powered chatbot grounded in PubMed medical literature; answers are cited, not hallucinated

### Technical
- Production-grade REST API with full auth, validation, and error handling
- Containerised with Docker — one command starts the full stack locally
- CI/CD via GitHub Actions — deploys automatically on merge to `main`
- MLflow experiment tracking and Evidently AI drift monitoring in production
- End-to-end encrypted health data with Auth0 authentication

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     CLIENT LAYER                         │
│          React Native (iOS/Android)  ·  Next.js PWA      │
└─────────────────────┬───────────────────────────────────┘
                      │ HTTPS + JWT
┌─────────────────────▼───────────────────────────────────┐
│                   API GATEWAY                            │
│              FastAPI  ·  Auth0 JWT  ·  Rate limiting     │
└──────┬────────────┬──────────────┬────────────┬─────────┘
       │            │              │            │
  ┌────▼───┐  ┌─────▼────┐  ┌────▼────┐  ┌───▼────┐
  │ User   │  │ Cycle    │  │Insights │  │ Chat   │
  │Service │  │ Service  │  │ Service │  │Service │
  └────────┘  └──────────┘  └─────────┘  └────────┘
                      │              │
┌─────────────────────▼──────────────▼───────────────────┐
│                     ML LAYER                             │
│  LSTM Predictor · RF Classifier · Isolation Forest · RAG │
│              MLflow tracking · Evidently AI              │
└──────┬──────────────┬─────────────┬──────────┬──────────┘
       │              │             │          │
  ┌────▼───┐  ┌───────▼──┐  ┌─────▼──┐  ┌───▼──────┐
  │Postgres│  │ PGVector  │  │ Redis  │  │   S3     │
  │  (DB)  │  │(Embeddings│  │(Cache) │  │(Artifacts│
  └────────┘  └───────────┘  └────────┘  └──────────┘
```

---

## Getting Started

### Prerequisites

- [Docker](https://docs.docker.com/get-docker/) and Docker Compose
- [Python 3.11+](https://python.org) (for running ML training locally)
- An [Auth0](https://auth0.com) account (free tier)
- Git

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/luna.git
cd luna
```

### 2. Set up environment variables

```bash
cp .env.example .env
```

Open `.env` and fill in the required values:

```env
# Database
DATABASE_URL=postgresql+asyncpg://luna:luna@db:5432/lunadb
REDIS_URL=redis://redis:6379

# Auth0 — create a free tenant at auth0.com
AUTH0_DOMAIN=your-tenant.auth0.com
AUTH0_AUDIENCE=https://luna-api
AUTH0_CLIENT_ID=your_client_id

# ML models (populated after training in Step 4)
MODEL_PATH=/app/ml_models/cycle_lstm.pt
SCALER_PATH=/app/ml_models/scaler.pkl
SYMPTOM_MODEL_PATH=/app/ml_models/symptom_clf.pkl

# OpenAI (for RAG chatbot — Phase 4)
OPENAI_API_KEY=sk-...

# Monitoring (Phase 5)
SENTRY_DSN=https://...@sentry.io/...
ENVIRONMENT=development
```

### 3. Start the full stack

```bash
cd docker
docker compose up --build
```

This starts:
| Service | URL |
|---|---|
| Luna API | http://localhost:8000 |
| API docs (Swagger) | http://localhost:8000/docs |
| MLflow UI | http://localhost:5000 |
| PostgreSQL | localhost:5432 |
| Redis | localhost:6379 |

### 4. Run database migrations

```bash
docker compose exec api alembic upgrade head
```

### 5. Train the ML models

```bash
cd ml
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Download dataset first (see Dataset section below)
python train.py                        # LSTM cycle predictor
python train_symptom_classifier.py     # Phase classifier
```

Trained models are saved to `ml/models/saved/` and mounted into the API container automatically.

### 6. Verify everything works

```bash
# Health check
curl http://localhost:8000/health
# → {"status": "ok", "service": "luna-api"}

# Get a cycle prediction (requires Auth0 JWT)
curl -X POST http://localhost:8000/predictions/next-cycle \
  -H "Authorization: Bearer YOUR_JWT" \
  -H "Content-Type: application/json" \
  -d '{"cycle_lengths": [28,27,29,28,30,27], "period_lengths": [5,5,4,5,6,5]}'
# → {"predicted_cycle_length": 28, "range_low": 26, "range_high": 30}
```

---

## Repository Structure

```
luna/
├── backend/                    # FastAPI application
│   ├── main.py                 # App entrypoint, middleware, router registration
│   ├── database.py             # SQLAlchemy async engine and session
│   ├── auth.py                 # Auth0 JWT verification middleware
│   ├── ml_inference.py         # LSTM model loading and inference
│   ├── ml_symptom.py           # Classifier loading and phase prediction
│   ├── models/                 # SQLAlchemy ORM models (DB tables)
│   │   ├── user.py
│   │   ├── cycle.py
│   │   ├── symptom.py
│   │   └── anomaly.py
│   ├── schemas/                # Pydantic request/response schemas
│   │   ├── cycle.py
│   │   ├── symptom.py
│   │   └── prediction.py
│   └── routers/                # API route handlers
│       ├── cycles.py
│       ├── symptoms.py
│       ├── predictions.py
│       ├── phase.py
│       ├── recommendations.py
│       └── chat.py
│
├── ml/                         # All ML code
│   ├── data/
│   │   ├── raw/                # Original datasets (never modified)
│   │   └── processed/          # Cleaned + synthetic data
│   ├── notebooks/              # EDA and exploration notebooks
│   │   └── 01_eda.ipynb
│   ├── features/
│   │   ├── engineer.py         # Sliding window sequence builder
│   │   └── symptom_features.py # Symptom one-hot encoder
│   ├── models/
│   │   ├── lstm_model.py       # CycleLSTM architecture
│   │   └── saved/              # Trained model artifacts
│   ├── anomaly/
│   │   └── detector.py         # Isolation Forest anomaly detection
│   ├── recommendations/
│   │   └── rules.py            # Phase-aware recommendation rules
│   ├── train.py                # LSTM training script
│   └── train_symptom_classifier.py
│
├── frontend/                   # React Native app (coming Phase 5)
│
├── docker/
│   ├── Dockerfile.backend
│   ├── docker-compose.yml      # Local dev stack
│   └── docker-compose.prod.yml # Production overrides
│
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions CI/CD
│
├── .env.example                # All required env vars (safe to commit)
├── .env                        # Actual secrets (never commit)
└── README.md
```

---

## ML Models

### Cycle Predictor — LSTM
Predicts the length of the next menstrual cycle from a sequence of the last 6 cycles.

| Property | Value |
|---|---|
| Architecture | 2-layer LSTM, hidden_size=64, dropout=0.2 |
| Input | (batch, 6, 3) — cycle_length, period_length, deviation from personal mean |
| Output | Predicted next cycle length in days |
| Target metric | MAE ≤ 2.5 days on real held-out data |
| Framework | PyTorch |
| Tracking | MLflow |

### Phase Classifier — Random Forest
Classifies the user's current hormonal phase from daily symptom logs.

| Property | Value |
|---|---|
| Architecture | RandomForestClassifier, n_estimators=200, class_weight=balanced |
| Input | 14 binary symptom flags + energy_level, mood_score, day_of_cycle, cycle_length |
| Output | Phase label + class probabilities for all 4 phases |
| Target metric | Accuracy ≥ 75% |
| Framework | scikit-learn |

### Anomaly Detector — Isolation Forest
Detects statistically irregular cycles at a per-user level.

| Property | Value |
|---|---|
| Architecture | IsolationForest, contamination=0.1, unsupervised |
| Input | cycle_length, deviation from mean, period_length, symptom_count, pain_level, mood_score |
| Output | Anomaly flag + score + human-readable explanation |
| Minimum data | 6 cycles per user |

### RAG Chatbot — LangChain + PGVector
Answers women's health questions grounded in PubMed medical literature.

| Property | Value |
|---|---|
| Architecture | Retrieval-Augmented Generation |
| Embedding model | sentence-transformers/all-MiniLM-L6-v2 |
| Vector store | PGVector (PostgreSQL extension) |
| Knowledge base | PubMed abstracts on menstrual health |
| Chain | LangChain retrieval chain → GPT-4 / Claude |

---

## Datasets

| Dataset | Contents | Source |
|---|---|---|
| Menstrual cycle (Kaggle) | ~3,000 cycles — length, period, LH surge, ovulation | kaggle.com → search "menstrual cycle dataset" |
| PRESTO Study | ~1,200 women, cycle + lifestyle vars | Harvard Dataverse |
| Apple Women's Health Study | Large-scale aggregated cycle data | research.apple.com/datasets |
| NHANES Women's Health | US cohort — hormones, symptoms, demographics | cdc.gov/nchs/nhanes |
| PubMed abstracts | Medical literature for RAG knowledge base | PubMed API via Biopython Entrez |

> **Synthetic data:** Luna augments small real datasets with physiologically-grounded synthetic cycles and symptom logs. All synthetic records carry `is_synthetic=True` and never enter the test set. Generation methodology is based on published clinical research.

---

## API Reference

Full interactive docs available at `http://localhost:8000/docs` when running locally.

### Endpoints

| Method | Endpoint | Description | Auth |
|---|---|---|---|
| `GET` | `/health` | Health check | No |
| `POST` | `/cycles/` | Log a new cycle | Yes |
| `GET` | `/cycles/` | Get cycle history | Yes |
| `POST` | `/symptoms/` | Log daily symptoms | Yes |
| `GET` | `/symptoms/{year}/{month}` | Get symptoms by month | Yes |
| `POST` | `/predictions/next-cycle` | Predict next cycle length | Yes |
| `POST` | `/phase/detect` | Detect current hormonal phase | Yes |
| `GET` | `/recommendations/today` | Get today's phase-aware tips | Yes |
| `POST` | `/chat` | RAG health chatbot | Yes |

All protected endpoints require a valid Auth0 JWT in the `Authorization: Bearer <token>` header.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI, Python 3.11, Pydantic v2 |
| Database | PostgreSQL 15, SQLAlchemy async, Alembic |
| Cache | Redis 7 |
| Vector store | PGVector |
| ML | PyTorch, scikit-learn, pandas, numpy |
| NLP / RAG | LangChain, sentence-transformers |
| Auth | Auth0, JWT |
| Containers | Docker, Docker Compose |
| CI/CD | GitHub Actions |
| Deployment | Railway / Render |
| ML tracking | MLflow |
| Monitoring | Evidently AI, Grafana, Sentry |
| Frontend | React Native, Next.js |

---

## Roadmap

- [x] Phase 1 — Backend foundation (FastAPI, PostgreSQL, Docker, Auth0)
- [x] Phase 2 — LSTM cycle predictor + MLflow tracking
- [x] Phase 3 — Symptom classifier, recommendation engine, anomaly detection
- [ ] Phase 4 — RAG chatbot (LangChain + PGVector + PubMed)
- [ ] Phase 5 — CI/CD, production deployment, drift monitoring
- [ ] Future — Wearable integration (Apple Health, Fitbit)
- [ ] Future — Skin/acne CNN tracker
- [ ] Future — Collaborative filtering recommendations
- [ ] Future — Doctor report PDF export

---

## Disclaimer

Luna is a health tracking and information tool, not a medical device. It does not diagnose, treat, cure, or prevent any medical condition. All anomaly notifications and health recommendations are prompts for further conversation with a qualified healthcare provider, not medical advice.

Menstrual health data is sensitive. Luna implements Auth0 authentication, HTTPS-only communication, and GDPR-compliant data deletion on request.

---

<div align="center">
Built with ❤️ for women's health
</div>