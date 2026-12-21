# Argos SIP — Scientific Integrity Platform

Graduation project: an evidence-based assistant that screens **Arabic** research manuscripts (PDF) — the MVP covers the first domain, **Sharia and Law**, and the platform is built to add more domains — for reference problems, unsupported claim-citation pairs, semantic similarity, and mis-quoted Quran verses, hadith attributions and legal articles, and shows every finding with its evidence in a split-screen dashboard. The human reviewer makes the final decision.

## Status

🚧 **Early stage / in active development.** The monorepo structure, contribution workflow, and local infrastructure (Postgres + Redis via Docker Compose) are in place, and the team is building the frontend, backend, AI service, and data tracks in parallel. There is no public live demo yet.

## My role — Mostafa Elgamal ([@Mostafa1Elgamal](https://github.com/Mostafa1Elgamal))

This is a **team graduation project**; I am not the sole author. My responsibilities are:

- **Repository maintainer** — I created and structured this monorepo, set up the branch/PR workflow, issue and PR templates, and the project board.
- **Backend co-owner** — I co-own `apps/api` (Node.js + Express: auth, admin, upload, pipeline runner, reports) and `docs/`, per [`.github/CODEOWNERS`](.github/CODEOWNERS).
- **Reviewer / integrator** — I review and merge pull requests from the frontend, AI, and data tracks into `develop`.

The React frontend, the FastAPI AI service, and the data/evaluation work are owned by my teammates (see the layout table below).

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
5. Never push to `main`/`develop` directly. Never commit secrets — use `.env` (see `.env.example`).

Full rules: [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) · Definition of Done: [docs/definition-of-done.md](docs/definition-of-done.md)

## Run locally (infrastructure only, for now)
```bash
cp .env.example .env
docker compose up -d      # Postgres + Redis
```
