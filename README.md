# PSA Code Sprint 2025 - BYTESIZE

🏆 BYTESIZE team at PSA Code Sprint 2025 (17–20 Oct) tackling the “Future-Ready Workforce – AI for Employee Growth and Engagement” track, finishing top 8–15 out of 400+ teams with a Commendation Prize.

## PSA ByteSize Platform

Full-stack workspace combining a FastAPI backend with a Next.js frontend to power PSA's internal talent and engagement experiences.

🌐 **Frontend:** [https://bytesize-frontend-gray.vercel.app](https://bytesize-frontend-gray.vercel.app)

🔌 **Backend:** [https://bytesize-backend.vercel.app](https://bytesize-backend.vercel.app)

## Visual Overview

The slides below capture the concept framing, experience walkthrough, and supporting architecture for the PSA ByteSize platform.

![Solution introduction](picture/Introduction.png)

### UI/UX Highlights

![Foundational pages](picture/UIUX_foundational_pages.png)

![Module pages](picture/UIUX_Modulepages.png)

### Technical Architecture

![Overall technical architecture](picture/overall_technical_architecture.png)


## Prerequisites

- Python 3.10+
- Node.js 18+ (with npm or yarn)
- DeepSeek API credentials configured in a `.env` file inside `backend/`

## Backend (FastAPI)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Set the following environment variables in `backend/.env`:

- `CHAT_PROVIDER=deepseek`
- `DEEPSEEK_API_KEY`
- `OPENAI_BASE_URL=https://api.deepseek.com`
- `OPENAI_CHAT_MODEL=deepseek-v4-flash`

Optional embedding variables:

- `EMBEDDING_PROVIDER`
- `EMBEDDING_API_KEY`
- `EMBEDDING_BASE_URL`
- `OPENAI_EMBED_MODEL`

Optional overrides:

- `CHATBOT_SOURCE_PATH`
- `CHATBOT_TOP_K`
- `CHATBOT_CHUNK_SIZE`
- `CHATBOT_CHUNK_OVERLAP`
- `PROMPT_DIR`
- `DATA_DIR`

### API Surface

- `POST /api/chatbot` — Retrieval-augmented PSA knowledge bot. If no embedding provider is configured, retrieval falls back to keyword matching over `data/content_psa.txt`.
- `POST /api/community/polish` — Tone-aware community post polishing.
- `POST /api/learning/recommendation` — Course fit analysis powered by `prompt/Learning_Hub_course_recommend.md`.
- `POST /api/career/navigator` — Career fit narrative and dimension scores following `prompt/Career_Navigator.md`.
- Supporting catalogue endpoints expose courses, jobs, wellness events, and employee profiles from `backend/data`.

## Frontend (Next.js)

```bash
cd frontend
npm install
npm run dev
```

Set `NEXT_PUBLIC_API_BASE_URL` in `frontend/.env.local` to the backend origin (for example `http://localhost:8000`).
An example file is provided as `frontend/.env.example`.

To produce a production build:

```bash
npm run build
npm run start
```

## Combined Local Development

1. Start the backend:
   ```bash
   cd backend
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```
2. In a separate terminal start the frontend:
   ```bash
   cd frontend
   npm run dev
   ```

The frontend proxies all API traffic to `NEXT_PUBLIC_API_BASE_URL`, so both services run independently without additional tooling.

## Vercel Deployment

Deploy this repository as two Vercel projects.

### 1. Backend project

Import the repository in Vercel and set the project root directory to `backend`.

Current production backend URL:

```text
https://bytesize-backend.vercel.app
```

Set these Vercel environment variables:

- `CHAT_PROVIDER=deepseek`
- `DEEPSEEK_API_KEY`
- `OPENAI_BASE_URL=https://api.deepseek.com`
- `OPENAI_CHAT_MODEL=deepseek-v4-flash`
- `CORS_ALLOW_ORIGINS=https://bytesize-frontend-gray.vercel.app`

Optional embedding variables:

- `EMBEDDING_PROVIDER`
- `EMBEDDING_API_KEY`
- `EMBEDDING_BASE_URL`
- `OPENAI_EMBED_MODEL`

After deployment, verify:

```bash
curl https://<backend-project>.vercel.app/healthz
```

### 2. Frontend project

Import the same repository in Vercel and set the project root directory to `frontend`.

Current production frontend URL:

```text
https://bytesize-frontend-gray.vercel.app
```

Set this Vercel environment variable to the deployed backend origin:

- `NEXT_PUBLIC_API_BASE_URL=https://bytesize-backend.vercel.app`

Then deploy the frontend project.

### LLM key validation

Validate the current DeepSeek credentials before relying on AI features:

```bash
cd backend
cp .env.example .env
# Fill .env with current credentials first.
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python test_openai/check_deepseek.py
```

If this check fails, the static catalogue APIs and health check can still run, but chatbot, polishing, learning recommendations, and career navigator requests will fail until valid DeepSeek credentials are configured.

## Validation

- Backend syntax gate: `cd backend && python -m compileall app`
- Backend local smoke test: `cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`
- Frontend production build: `cd frontend && npm run build`
