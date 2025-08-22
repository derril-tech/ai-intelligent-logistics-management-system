# THE PROJECT BRIEF #

# Project Name #

# Product Description / Presentation #


# FreightPilot IQ

### The AI Logistics Command Center for Real‑Time, Profitable, On‑Time Operations

**Tagline:** *Predict. Orchestrate. Deliver.*

---

## Executive Product Pitch

FreightPilot IQ is a next‑gen, AI‑first logistics management platform that unifies planning, dispatch, tracking, and exception handling into a single real‑time command center. It blends **predictive ETA**, **dynamic routing**, **capacity forecasting**, and **autonomous playbooks** to cut costs, raise on‑time performance, and delight shippers & consignees. Built on Next.js + FastAPI with PostgreSQL/pgvector and Redis, FreightPilot IQ scales to **10,000+ concurrent ops users** and **millions of events/day**, with sub‑second UI updates via WebSockets.

**Key Outcomes**

* ↓ **Transportation cost** (−12–25%) via consolidation, smart tendering, and live re‑routing.
* ↑ **OTIF** (on‑time, in‑full) by 8–15% with predictive alerts & proactive recovery.
* ↓ **Exceptions** by 30–40% through autonomous SOP playbooks.
* ↑ **Planner productivity** 2–3× with AI copilots and workflow automation.

**Who It’s For**
Logistics providers (3PL/4PL), parcel & LTL networks, retailers/brands with DTC, manufacturers, last‑mile fleets, and marketplace platforms.

---

## Core Capabilities

* **AI Route Optimization & Re‑optimization** (multi‑stop, time windows, driver HOS, equipment, geofencing, weather & traffic).
* **Predictive ETA & Risk Scoring** using pgvector similarity + learned delay patterns.
* **Capacity Forecasting & Smart Tendering** (carrier scorecards, price/ETA tradeoffs, carrier/driver preference learning).
* **Live Control Tower** with **Real‑Time Events** (GPS, ELD, scans) and **Autonomous Playbooks** for exceptions (missed pickup, delay at hub, temp breach, route deviation).
* **Shipment Lifecycle** (quote → plan → tender → pick/pack → linehaul → cross‑dock → last‑mile → proof‑of‑delivery).
* **Customer Comms** (proactive email/SMS, branded tracking, delay explanations, self‑service reschedule windows).

**Differentiators**

* **Vector AI for Logistics:** lane, stop, and facility embeddings for ETA, dwell prediction, and anomaly explanations.
* **Hybrid Orchestration:** rules + LLM (GPT‑4/Claude) agents **with grounding** from your data (no hallucinations) using constrained tool use.
* **Edge‑ready Telemetry Ingest:** elastic Kafka/RabbitMQ optional, with streaming transforms and idempotent writes.

---

## Reference Architecture

* **Frontend:** Next.js 14 (App Router) + React 18 + TypeScript + Tailwind; SWR/React Query for data fetching; Zustand/Context for lightweight global state; shadcn/ui components; Mapbox/Leaflet for maps; WebSockets for live ops; WCAG 2.1 AA.
* **Backend:** FastAPI (async) + Python 3.10+ (compatible with 3.9+); SQLAlchemy 2.0; Pydantic v2; JWT auth; Redis cache & queues; Celery/RQ workers; pgvector for embeddings; LangChain tool‑driven LLM orchestration; rate limiting & audit logging.
* **Data:** PostgreSQL (OLTP) with partitioning for events; S3/GCS for documents; optional parquet lake for BI; Redis Streams for bursty telemetry.
* **Deploy:** Vercel (FE), Render (BE) or containerized on AWS/GCP/Azure; IaC via Terraform; CI/CD with GitHub Actions; zero‑downtime migrations.

```
[User/UI] ⇆ WebSockets/API ⇆ FastAPI Gateways ⇆ Services (Planning, Tracking, Tendering, Pricing, ETA, Alerts, Playbooks) ⇆ PostgreSQL/Redis/pgvector
                                                     ↘ LLM Tools (GPT‑4/Claude via LangChain) ↘ External Carriers/Telematics/Maps/Weather
```

---

## Frontend Architecture (Extensive)

* **App Shell & Routing**

  * Next.js 14 App Router; server actions for secure mutations; middleware for auth/locale/AB.
* **UI & Theming**

  * Tailwind + shadcn/ui; dark/light with system preference, per‑team themes; motion via Framer Motion.
* **State & Data**

  * React Query for server cache (stale‑while‑revalidate); optimistic updates for dispatch ops; websocket event reducers.
* **Real‑Time UX**

  * Live tracking map layers (stops, routes, heatmaps), incident toasts, activity feed, presence indicators.
* **Accessibility**

  * Keyboard‑first flows, ARIA roles, high‑contrast mode, focus traps on modals; screen‑reader labels on map overlays.
* **Key Screens**

  * Control Tower, Load Builder (drag‑drop), Route Planner (multi‑stop), Carrier Tender Board, Facility Pulse (dwell), Exception Workbench, Customer Tracking, Analytics.
* **Error/Resilience**

  * Error boundaries per route, retry policies, offline cache for mobile field tablets.
* **Security on FE**

  * HttpOnly cookies for refresh; CSRF for server actions; Content‑Security‑Policy; map token scoping.

---

## Backend Architecture (Extensive)

* **Gateway & Auth**

  * FastAPI routers (versioned), JWT access + refresh flows, RBAC/ABAC policies; SSO (SAML/OIDC) hooks.
* **Core Services**

  * **Planning Service:** VRP/TSP with constraints (time windows, HOS, capacity, skills). Heuristics + OR‑Tools; supports incremental re‑optimization.
  * **ETA Service:** gradient models + vector similarity over lanes/facilities/weather; Kalman‑smoothed GPS; outputs ETA + risk band.
  * **Tendering Service:** carrier scoring (price, SLA, historical performance), auction/tender logic with timeouts & auto‑fallbacks.
  * **Tracking & Telemetry:** webhook/stream ingest (ELD, telematics, scans), dedupe/idempotency, geofencing, anomaly detection.
  * **Playbooks/Automation:** rule engine + LLM tool‑use (structured) to trigger mitigations (re‑slot dock, reassign driver, notify consignee, re‑price).
  * **Pricing/Quoting:** rate cards + spot quotes; integrates external rate APIs.
  * **Docs/Images:** POD, BOL, labels; extraction/OCR (optional); virus scan.
* **Data Layer**

  * PostgreSQL (partitioned tables for events/positions), **pgvector** for lane/facility/shipment embeddings; SQLAlchemy 2.0 async session; read replicas for analytics.
  * Redis: hot caches (shipment, vehicle, facility dwell), distributed locks, job queues.
* **Messaging**

  * Native WebSockets via FastAPI + Uvicorn; optional Kafka/RabbitMQ adaptors for high‑volume ingest; outbox pattern for delivery guarantees.
* **Observability**

  * OpenTelemetry traces/metrics/logs; Prometheus + Grafana; structured logs (JSON), request IDs, audit trails.
* **Security/Compliance**

  * TLS everywhere, KMS/Secrets Manager, AES‑256 at rest; field‑level encryption for PII; rate limiting & WAF; GDPR/CCPA tooling; IP allow‑listing; tamper‑evident audit logs.
* **SRE & Resilience**

  * Blue/green deploys; circuit breakers, retries with backoff; chaos testing; RPO ≤ 5 min, RTO ≤ 15 min; PITR for Postgres.

---

## Data Model (Representative)

* **accounts**(id, name, tier, settings)
* **users**(id, account\_id, role, email, mfa\_enabled, …)
* **facilities**(id, geohash, tz, dwell\_profile\_embedding **vector**)
* **vehicles**(id, type, capacity, features, current\_location)
* **drivers**(id, hours\_of\_service, skills)
* **shipments**(id, account\_id, origin\_id, dest\_id, service\_level, weight, cube, hazmat\_flag, promised\_at, status)
* **stops**(id, shipment\_id, facility\_id, window\_start, window\_end, sequence)
* **routes**(id, vehicle\_id, date, cost\_estimate, distance\_km, status)
* **route\_stops**(route\_id, stop\_id, eta, etd)
* **positions**(id, vehicle\_id, ts, lat, lon, speed, heading) *partitioned*
* **events**(id, entity\_type, entity\_id, ts, code, payload\_json) *partitioned*
* **tenders**(id, shipment\_id, carrier\_id, status, price, expires\_at)
* **embeddings**(id, type, ref\_id, vec **vector(768)**)
* **alerts**(id, entity\_type, entity\_id, severity, reason, action\_taken, owner\_id)

Indexes: geospatial (gist), time‑series (BRIN), vector ANN indexes (ivfflat/hnsw) on **embeddings.vec**.

---

## AI & Optimization Layer

* **Models**: GPT‑4 + Claude (reasoning/agent), ETA regressors (XGBoost/LightGBM), dwell predictors, anomaly classifiers.
* **pgvector Use Cases**: lane similarity for ETA cold‑start, facility look‑alikes for dwell, semantic dedupe for exceptions.
* **Guardrails**: grounding with tool‑calls only (no free‑form actions), JSON schema validation, retrieval from Postgres (RAG) before LLM respond, human‑in‑the‑loop confirmations on high‑impact actions.
* **Playbook Examples**: *“Delay > 25 min at cross‑dock”* ⇒ re‑slot dock + notify consignee with revised ETA & reason + update carrier score.

---

## Integrations (Examples)

* **Telematics/ELD**: Samsara, Geotab, Verizon Connect.
* **Maps/Traffic/Weather**: Mapbox, Google Maps, OpenWeather, NOAA.
* **Rates/Carriers**: project44, FourKites, carrier portals; parcel (UPS, FedEx, DHL APIs).
* **Docs**: S3/GCS; optional OCR (Textract/Vision).
* **Messaging**: Twilio/SendGrid for SMS/email.

---

## API Surface (Selected)

**REST (FastAPI)**

* `POST /auth/login` `POST /auth/refresh`
* `GET /shipments` `POST /shipments` `PATCH /shipments/{id}`
* `POST /plan/routes` *(inputs: stops, constraints)*
* `POST /tender/{shipment_id}` `POST /tender/{id}/respond`
* `GET /eta/{entity_type}/{id}`
* `POST /playbooks/execute` *(action: reroute, reslot, notify)*
* `GET /facilities/{id}/dwell-profile`
* `GET /analytics/kpis`

**WebSocket Topics**

* `ws://.../events` (shipment, route, tender, alert)
* `ws://.../positions/{vehicle_id}`
* `ws://.../exceptions`

---

## Environment & Config (.env)

* `DATABASE_URL`, `REDIS_URL`, `VECTOR_DIM=768`, `JWT_SECRET`, `JWT_EXPIRES_MIN=15`, `REFRESH_EXPIRES_HRS=24`,
  `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `MAPBOX_TOKEN`, `SENTRY_DSN`, `ALLOWED_ORIGINS`, `EMAIL_PROVIDER_KEY`.

---

## Security & Compliance

* MFA/SSO, SCIM provisioning, field‑level encryption for PII, data residency options, processor agreements, audit exports (CSV/NDJSON), immutable log vault.

---

## Observability & SLOs

* **SLOs**: API p95 < 300ms, WS round‑trip < 200ms, **99.9% uptime**.
* **Dashboards**: request rate/error/latency, ETA accuracy, on‑time %, exception MTTR, tender acceptance %.

---

## Performance & Scale Patterns

* DB partitioning (by month/account\_id), read replicas, connection pooling, Redis hot sets, ANN indexes for vector search, back‑pressure on telemetry, batched writes, server‑driven pagination (keyset).

---

## Testing & Quality

* **Backend**: pytest + httpx; unit/integration; contract tests for carriers; load tests (k6/Locust).
* **Frontend**: Vitest + Testing Library + Playwright e2e; a11y (axe).
* **AI**: golden datasets for ETA/LLM, regression dashboards, prompt unit tests.

---

## Delivery Plan

1. **Phase 1 (Weeks 1–3)**: Core data model, auth, telemetry ingest, basic shipment CRUD.
2. **Phase 2 (Weeks 4–6)**: Route planning, live map, WS events, baseline ETA.
3. **Phase 3 (Weeks 7–9)**: Tendering, playbooks, customer comms, analytics v1.
4. **Phase 4 (Weeks 10–12)**: Hardening, perf tuning, SOC2 controls, roll‑out.

---

## Success KPIs

* OTIF, km/stop, cost/leg, dwell variance, exception MTTR, tender acceptance, ETA MAE, planner loads/FC/day, NPS of shippers.

---

## Claude‑Ready Prompts (Tailored)

**Prompt 1 — Project Setup & Architecture**
“Create the complete project structure and architecture for **FreightPilot IQ**. Set up the Next.js 14 frontend with TypeScript and Tailwind CSS; FastAPI backend with SQLAlchemy and JWT authentication; PostgreSQL schema with **pgvector**; and deployment config for Vercel (FE) and Render (BE). Include config files, environment variables, and modular service layout (planning, ETA, tendering, tracking, playbooks).”

**Prompt 2 — Core Backend Implementation**
“Implement the FastAPI backend: async SQLAlchemy 2.0 models; JWT auth with RBAC; services for planning (OR‑Tools), ETA (models + vector similarity), tendering, tracking, playbooks; REST endpoints and WebSocket hubs; Redis caching; structured logging and error handling.”

**Prompt 3 — Frontend Components & UI**
“Build the Next.js 14 frontend: Control Tower, Route Planner, Tender Board, Exception Workbench, Customer Tracking; Tailwind responsive UI with dark/light mode; real‑time updates via WebSockets; a11y WCAG 2.1 AA.”

**Prompt 4 — AI Integration & Features**
“Wire GPT‑4 and Claude via LangChain tool‑calling for *explainable* suggestions and autonomous playbooks (grounded with data). Implement pgvector embeddings for lanes/facilities; file upload to cloud storage; email/SMS notifications; ensure deterministic fallbacks.”

**Prompt 5 — Deployment & Optimization**
“Prepare for production: CI/CD, Vercel + Render configs, perf budgets (p95 <300ms), load tests, security best practices, OpenAPI/Swagger docs, monitoring/alerts, and runbooks for incident response.”

---

## Quick Start (Dev Snippets)

* **Migrations:** `alembic revision --autogenerate && alembic upgrade head`
* **Vector Index:** `CREATE INDEX idx_embeddings_vec ON embeddings USING ivfflat (vec vector_l2_ops) WITH (lists = 100);`
* **WS Subscribe:** `wss://api.freightpilot.ai/events?topic=shipments`

---

### The Result

A battle‑tested, AI‑native **Logistics Command Center** that plans smarter, reacts faster, and communicates better—turning complexity into competitive advantage.



FOLLOW THIS 8 STEP PLAN TO PREPARE THE INFRASTRUCTURE
-----------------------------------------------------

# 🚀 Claude Fullstack Repo Prep – Optimized 8 Step Plan

  
The goal: build an extensive frontend + backend scaffold so Claude Code only has to finish ~20% of the work.  
Each step must be **completed ** before advancing  (this is important).
IMPORTANT: YOU ARE BUILDING ONLY THE INFRASTRUCTURE OF THE APPLICATION NOT THE APPLICATION ITSELF !!!. FOLLOW THE STEPS IN NUMERICAL ORDER !!! starting from step 1.
You are doing the groundwork for the application, including setting up the folder structure, configuration files, and any necessary boilerplate code.
IMPORTANT: the checklist in each step has to be checked off 100% before moving to the next step. And always provide comments to your code blocks so that even a non-tech person can understand what you have done.

---

## STEP 1 — Build the Rich Infrastructure
Create a **deep scaffold** for both frontend and backend so Claude code can recognize the architecture immediately.

- Build a **frontend app shell** with routing, placeholder pages, components, and styling setup.  
- Build a **backend app shell** with API structure, health endpoint, and config in place.  
- Include `REPO_MAP.md`, `API_SPEC.md`, and a draft `CLAUDE.md` in the `docs/` folder.  (create the docs folder if it does not  already exist)
- Add **TODO markers and folder-level `_INSTRUCTIONS.md`** files so Claude knows exactly where to add logic.

**Deliverables**
- Frontend app shell with routing, placeholder pages, components, and styling setup  
- Backend app shell with API structure, health endpoint, and config  
- `docs/REPO_MAP.md`, `docs/API_SPEC.md` (stub), and draft `docs/CLAUDE.md`  
- TODO markers + folder-level `_INSTRUCTIONS.md` files  

**Checklist**
- [ ] Frontend scaffold built  
- [ ] Backend scaffold built 
- [ ] Docs folder created with drafts (`REPO_MAP.md`, `API_SPEC.md`, `CLAUDE.md`)  
- [ ] TODO markers and `_INSTRUCTIONS.md` stubs in place  

---

## STEP 2 — Enrich the Scaffold
If the repo looks shallow, enrich it so Claude needs fewer leaps of imagination.  

Add:
- Sample frontend routes and components (`/`, `/about`, `/dashboard`)  
- Domain model stubs and types/interfaces  
- Mock data + fixtures for UI flows  
- README files with quick run instructions for both frontend and backend  
- Instructions embedded in folders (e.g. `CLAUDE_TASK: …`)

**Deliverables**
- Sample routes and pages (`/`, `/about`, `/dashboard`)  
- Domain model stubs and type definitions  
- Mock data and fixtures for UI flows  
- README files for frontend and backend with run instructions  
- Folder-level instructions (`_INSTRUCTIONS.md`)  

**Checklist**
- [ ] At least 2–3 sample routes/pages exist  
- [ ] Domain types/interfaces stubbed out  
- [ ] Mock data + fixtures included  
- [ ] README_FRONTEND.md and README_BACKEND.md added  
- [ ] Each folder has `_INSTRUCTIONS.md` where relevant 

---

## STEP 3 — Audit for Alignment
Check that the scaffold actually matches the product brief, tech specs, and UX /UI goals.
Add additional UI/UX elements (if needed) to make the application visually appealing (and update the design requirements after that)

- Do navigation and pages reflect the product’s main flows?  
- Do API endpoints match the UI needs?  
- Is the chosen tech stack consistent (no unused or conflicting libraries)?  
- Is the UX direction reflected (design tokens, layout, component stubs)?

**Deliverables**
- Alignment review across Product ↔ UI/UX ↔ Tech  
- Identify any missing flows, mismatched libraries, or conflicting instructions  

**Checklist**
- [ ] Navigation structure matches product journeys  
- [ ] Components/pages map to required features  
- [ ] API endpoints cover MVP needs  
- [ ] No contradictory or unused technologies  

---

## STEP 4 — Document the Architecture
Now make the docs **Claude-ready**:

- **REPO_MAP.md**: Full repo breakdown with roles of each folder  
- **API_SPEC.md**: Endpoints, payloads, error handling  
- **CLAUDE.md**: Editing rules, coding conventions, AI collaboration guidelines  

These three files are the **context backbone** Claude will use to understand the repo.

**Deliverables**
- `REPO_MAP.md`: full repo breakdown with folder purposes  
- `API_SPEC.md`: endpoints, models, error conventions  
- `CLAUDE.md`: collaboration rules, editing boundaries  

**Checklist**
- [ ] REPO_MAP.md fully describes structure  
- [ ] API_SPEC.md covers all MVP endpoints and schemas  
- [ ] CLAUDE.md includes project overview, editing rules, examples  

---

## STEP 5 — Improve the Prompt
Enhance the prompt (in `docs/PROMPT_DECLARATION.md`) with details Claude needs:

- FE/BE boundaries and data contracts  
- UX guidelines (states, accessibility, interaction patterns)  
- Performance budgets (bundle size, API latency)  
- Security constraints (auth, rate limits, PII handling)  
- Testing expectations (unit, integration, end-to-end)

**Deliverables**
- FE/BE boundaries and contracts  
- UX guidelines (states, accessibility, patterns)  
- Performance budgets (bundle size, latency targets)  
- Security constraints (auth, PII, rate limits)  
- Testing expectations  

**Checklist**
- [ ] Prompt includes FE/BE division of responsibility  
- [ ] UX principles and design tokens specified  
- [ ] Performance/security/testing requirements added  
- [ ] Prompt is concrete and actionable for Claude  

---

## STEP 6 — Expert Audit of the Prompt
Now do a **meticulous audit** of the one-page prompt declaration.

- Add Frontend Architecture, Backend Architecture, Design requirements, Core Integrations, Success Criteria, Implementation Guidelines and Security & Compliance categories from this Project Brief to the prompt declaration.
- Remove inconsistencies, duplicates, or unused technologies  
- Ensure Tech Stack → Product → Scaffold alignment (no mismatches)  
- Add UI/UX details that make the product visually appealing and usable  
- Double-check frontend and backend folders are ready  
- Confirm editing boundaries are clear (what Claude can/can’t touch)  
- Make the declaration **battle-tested and handoff-ready**

**Deliverables**
- Remove inconsistencies/duplicates  
- Ensure stack ↔ product ↔ scaffold alignment  
- Add UI/UX and accessibility details  
- Clarify file boundaries (editable vs do-not-touch)  
- Confirm prompt uses Claude-friendly syntax  

**Checklist**
- [ ] No unused or contradictory tech remains  
- [ ] UI/UX directives are product-specific and sufficient  
- [ ] Editing boundaries explicitly defined  
- [ ] Prompt syntax uses clear, imperative instructions  

---

## STEP 7 — Bird’s-Eye Repo Review
Do a quick top-level scan for missing pieces:

- All folders contain either code or `_INSTRUCTIONS.md`  
- `.env.example` files exist for both frontend and backend  
- CI/CD config is present and not trivially broken  
- Run scripts (`npm run dev`, `uvicorn …`) work end-to-end  
- No orphan TODOs without clear ownership

**Deliverables**
- Verify all core files exist  
- Confirm environment, CI, and scripts work end-to-end  

**Checklist**
- [ ] Every folder has code or `_INSTRUCTIONS.md`  
- [ ] `.env.example` present for both frontend and backend  
- [ ] CI pipeline triggers and passes basic checks  
- [ ] Dev script (`scripts/dev.sh`) runs both FE and BE  

---

## STEP 8 — Finalize CLAUDE.md
This is where Claude gets its **onboarding pack**. Make sure `CLAUDE.md` includes:

- **Project Overview**: one-paragraph purpose, stack, goals, target users  
- **Folder & File Structure**: what’s editable vs do-not-touch  
- **Coding Conventions**: style guides, naming rules, commenting expectations  
- **AI Collaboration Rules**: response format, edit rules, ambiguity handling  
- **Editing Rules**: full-file vs patches, locked files  
- **Dependencies & Setup**: frameworks, services, env vars  
- **Workflow & Tools**: how to run locally, FE/BE boundary, deployment notes  
- **Contextual Knowledge**: product quirks, domain rules, business logic caveats  
- **Examples**: good vs bad AI answer

**Deliverables**
- Project overview (purpose, stack, goals, users)  
- Folder & file structure with editable vs do-not-touch  
- Coding conventions (style, naming, commenting)  
- AI collaboration rules (response style, edit rules, ambiguity handling)  
- Dependencies and setup instructions  
- Workflow, deployment notes, contextual knowledge  
- Good vs bad answer examples  
- Fill out all the missing information in the CLAUDE.md file

**Checklist**
- [ ] Project overview section filled in  
- [ ] File boundaries clearly defined  
- [ ] Coding/style conventions included  
- [ ] AI collaboration & editing rules written  
- [ ] Dependencies & env notes covered  
- [ ] Workflow & deployment info added  
- [ ] Contextual knowledge documented  
- [ ] Good vs bad examples included  
- [ ] CLAUDE.md file does not miss any important information

---

# ✅ Outcome
When this 8-step plan is followed:
- The repo is a **rich, opinionated scaffold** (80% done).  
- Docs give Claude **clear boundaries + context**.  
- The one-page prompt is **battle-tested** and aligned.  
- Claude Code can safely and efficiently generate the missing 20%.  












