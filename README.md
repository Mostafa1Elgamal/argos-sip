# Argos SIP — Scientific Integrity Platform

Graduation project: an evidence-based assistant that screens **Arabic** research manuscripts (PDF) — the MVP covers the first domain, **Sharia and Law**, and the platform is built to add more domains — for reference problems, unsupported claim–citation pairs, semantic similarity, and mis-quoted Quran verses, hadith attributions and legal articles, and shows every finding with its evidence in a split-screen dashboard. The human reviewer makes the final decision.

## Repository layout
| Folder | What | Owners |
|---|---|---|
| `apps/api` | Node.js + Express backend (auth, admin, upload, pipeline runner, reports) | BE-1, BE-2 |
| `apps/web` | React + Vite frontend (dashboard, admin, upload) | FE-1, FE-2 |
| `services/ai` | Python + FastAPI AI service (Arabic parsing, stages 3.1, 3.3, 3.5) | AI-1, AI-2 |
| `data` | Notebooks & scripts for corpus and evaluation (NO big files) | DA-1, DA-2 |
| `docs` | Contracts, decisions (ADRs), Chapter 4 notes | everyone |
| `labs` | Week-1 learning projects (not production code) | everyone |

## How we work (short)
1. Pick your issue from the Project board, move it to **In Progress**.
2. Branch from `develop`: `feat/<TICKET-ID>-short-name` (e.g. `feat/BE-10-notes-lab`).
3. Small commits: `feat: ...`, `fix: ...`, `docs: ...`, `chore: ...`.
4. Open a PR to `develop`, fill the template, request a review. 1 approval needed.
5. Never push to `main` / `develop` directly. Never commit secrets — use `.env` (see `.env.example`).

Full rules: [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) · Definition of Done: [docs/definition-of-done.md](docs/definition-of-done.md)

## Run locally (infrastructure only, for now)
```bash
cp .env.example .env
docker compose up -d      # Postgres + Redis
```
