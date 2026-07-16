# PSA Code Sprint 2025 - BYTESIZE

[English](#english) · [中文](#中文)

<a id="english"></a>

🏆 BYTESIZE team at PSA Code Sprint 2025 (17–20 Oct) tackling the “Future-Ready Workforce – AI for Employee Growth and Engagement” track, finishing in the top 2–4% (8–15 out of 400+ teams) with a Commendation Prize.

## PSA ByteSize Platform

Full-stack workspace combining a FastAPI backend with a Next.js frontend to power PSA's internal talent and engagement experiences.

🌐 **Live Demo:** [https://bytesize-frontend-gray.vercel.app](https://bytesize-frontend-gray.vercel.app)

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

---

<a id="中文"></a>

## 中文

🏆 BYTESIZE 团队参加 PSA Code Sprint 2025（10 月 17–20 日）的“Future-Ready Workforce – AI for Employee Growth and Engagement”赛道，最终从 400 多支队伍中位列第 8–15 名（前 2%–4%），获得 Commendation Prize。

## PSA ByteSize 平台

一个全栈工作空间，将 FastAPI 后端与 Next.js 前端结合，为 PSA 内部人才发展和员工参与体验提供支持。

🌐 **在线演示：** [https://bytesize-frontend-gray.vercel.app](https://bytesize-frontend-gray.vercel.app)

## 视觉概览

以下幻灯片展示了 PSA ByteSize 平台的概念背景、体验流程和支撑架构。

![解决方案介绍](picture/Introduction.png)

### UI/UX 亮点

![基础页面](picture/UIUX_foundational_pages.png)

![模块页面](picture/UIUX_Modulepages.png)

### 技术架构

![整体技术架构](picture/overall_technical_architecture.png)

## 前置要求

- Python 3.10+
- Node.js 18+（使用 npm 或 yarn）
- 在 `backend/` 内的 `.env` 文件中配置 DeepSeek API 凭据

## 后端（FastAPI）

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

在 `backend/.env` 中设置以下环境变量：

- `CHAT_PROVIDER=deepseek`
- `DEEPSEEK_API_KEY`
- `OPENAI_BASE_URL=https://api.deepseek.com`
- `OPENAI_CHAT_MODEL=deepseek-v4-flash`

可选的嵌入模型变量：

- `EMBEDDING_PROVIDER`
- `EMBEDDING_API_KEY`
- `EMBEDDING_BASE_URL`
- `OPENAI_EMBED_MODEL`

可选的覆盖变量：

- `CHATBOT_SOURCE_PATH`
- `CHATBOT_TOP_K`
- `CHATBOT_CHUNK_SIZE`
- `CHATBOT_CHUNK_OVERLAP`
- `PROMPT_DIR`
- `DATA_DIR`

### API 接口

- `POST /api/chatbot` — 基于检索增强的 PSA 知识机器人。如果未配置嵌入模型提供方，检索会回退为在 `data/content_psa.txt` 上进行关键词匹配。
- `POST /api/community/polish` — 根据语气要求润色社区帖子。
- `POST /api/learning/recommendation` — 由 `prompt/Learning_Hub_course_recommend.md` 驱动的课程匹配分析。
- `POST /api/career/navigator` — 按照 `prompt/Career_Navigator.md` 生成职业匹配叙述和各维度评分。
- 辅助目录接口会从 `backend/data` 提供课程、职位、健康活动和员工资料。

## 前端（Next.js）

```bash
cd frontend
npm install
npm run dev
```

在 `frontend/.env.local` 中将 `NEXT_PUBLIC_API_BASE_URL` 设置为后端地址（例如 `http://localhost:8000`）。
仓库已提供示例文件 `frontend/.env.example`。

生成生产构建：

```bash
npm run build
npm run start
```

## 本地联合开发

1. 启动后端：
   ```bash
   cd backend
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```
2. 在另一个终端中启动前端：
   ```bash
   cd frontend
   npm run dev
   ```

前端会将所有 API 流量代理至 `NEXT_PUBLIC_API_BASE_URL`，因此两个服务可以独立运行，无需额外工具。

## Vercel 部署

将本仓库部署为两个 Vercel 项目。

### 1. 后端项目

在 Vercel 中导入本仓库，并将项目根目录设置为 `backend`。

当前生产后端 URL：

```text
https://bytesize-backend.vercel.app
```

设置以下 Vercel 环境变量：

- `CHAT_PROVIDER=deepseek`
- `DEEPSEEK_API_KEY`
- `OPENAI_BASE_URL=https://api.deepseek.com`
- `OPENAI_CHAT_MODEL=deepseek-v4-flash`
- `CORS_ALLOW_ORIGINS=https://bytesize-frontend-gray.vercel.app`

可选的嵌入模型变量：

- `EMBEDDING_PROVIDER`
- `EMBEDDING_API_KEY`
- `EMBEDDING_BASE_URL`
- `OPENAI_EMBED_MODEL`

部署后进行验证：

```bash
curl https://<backend-project>.vercel.app/healthz
```

### 2. 前端项目

在 Vercel 中导入同一个仓库，并将项目根目录设置为 `frontend`。

当前生产前端 URL：

```text
https://bytesize-frontend-gray.vercel.app
```

将以下 Vercel 环境变量设置为已部署的后端地址：

- `NEXT_PUBLIC_API_BASE_URL=https://bytesize-backend.vercel.app`

然后部署前端项目。

### LLM 密钥验证

在依赖 AI 功能前，验证当前 DeepSeek 凭据：

```bash
cd backend
cp .env.example .env
# Fill .env with current credentials first.
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python test_openai/check_deepseek.py
```

如果检查失败，静态目录 API 和健康检查仍可运行，但聊天机器人、内容润色、学习推荐和职业导航请求会失败，直至配置有效的 DeepSeek 凭据。

## 验证

- 后端语法检查：`cd backend && python -m compileall app`
- 后端本地冒烟测试：`cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`
- 前端生产构建：`cd frontend && npm run build`
