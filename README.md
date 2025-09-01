# ai-kb-open

Open-core **Smart Knowledge Base** with **auto-tagging** and **PDPL-aware** scaffolding for KSA financial advisors.

- **Core (Apache-2.0):** KB + auto-tagging + PDPL primitives (consent, purpose, audit, DSR).  
- **EE (BSL stub):** connectors & pipelines defined in `ee/` (not built by default).

## Quick Start

```bash
git clone <your-fork-url> ai-kb-open
cd ai-kb-open
cp .env.example .env
docker compose up --build
# API: http://localhost:8000/docs
# Pricing page: http://localhost:8000/pricing
```

### Core API (FastAPI)
- `POST /kb/import` — upsert resources
- `GET /kb/resources?q=...&skill=...&project=...&event=...` — filter
- `POST /kb/autotag` — auto-tags a resource
- `GET /kb/export` — export KB
- `POST /privacy/consents`, `GET /privacy/consents` — PDPL consent
- `POST /privacy/dsr` (create), `/privacy/dsr/export`, `/privacy/dsr/delete`
- `GET /pricing` — static pricing matrix

Use header: `x-api-key: devkey123` (change in `.env`).

### Open-Core vs EE

| Feature | Core (OSS) | EE (Pro) |
|---|---|---|
| KB + auto-tagging | ✅ | ✅ |
| PDPL primitives (consent, audit, DSR) | ✅ | ✅ |
| Open Banking AIS/PIS connectors | — | ✅ |
| RAG over SDB guides + reason codes (XAI) | — | ✅ |
| Arabic ASR + Arabic NLP pipeline | — | ✅ |
| Fairness & red-team CI gates | — | ✅ |
| Multi-tenant admin + analytics | — | ✅ |

## Development

```bash
pip install -e .
uvicorn src.app.main:create_app --reload
pytest -q
```

## License

- Core: **Apache-2.0** (see `LICENSE`)
- EE: **BSL 1.1** (see `ee/LICENSE` and `README-EE.md`)
