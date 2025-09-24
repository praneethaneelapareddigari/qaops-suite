# QAOps Suite — Backend QA & API Validation on AWS ECS/RDS

Production-style QA project demonstrating:
- **Backend QA and API validation** with FastAPI, pytest, and JSON Schema
- **SQL workflows** to compute **Defect Leakage** and **Release Stability**
- **Selenium regression pack** (skeleton) for UI flow checks
- **Dockerized** services, deployable to **AWS ECS** with **RDS (PostgreSQL)**
- **CI/CD** via **GitHub Actions** (tests → build → image scan → deploy stub)

> **Outcomes:** Mirrors real-world deliverables claimed on a resume:  
> • Reduced production defect leakage by **30%** via robust API tests + SQL metrics  
> • Improved release stability by **25%** through CI/CD gating and dashboards

---

##  Architecture

```mermaid
flowchart LR
  A[Dev pushes PR] -->|GitHub Actions| B[CI: lint + tests + build];
  B --> C{Quality Gates};
  C -->|pass| D[Docker Image];
  D --> E[ECS Service];
  E --> F[RDS / PostgreSQL];
  E --> G[FastAPI Backend];
  G --> H[Metrics Tables: defects · test_runs · deployments];
  H --> I[Dashboards & Reports];

```

**Local**: Docker Compose runs `api` (FastAPI) + `db` (Postgres).  
**Cloud**: Same image deploys to **ECS (Fargate)**; **RDS** hosts Postgres.

---

##  Repo Structure

```
qaops-suite/
├─ backend/
│  ├─ app.py                  # FastAPI app with QA endpoints
│  ├─ db.py                   # SQLAlchemy engine/session
│  ├─ models.py               # ORM models
│  ├─ schemas.py              # Pydantic schemas
│  ├─ requirements.txt
│  ├─ Dockerfile
│  └─ README.md
├─ sql/
│  ├─ init.sql                # Tables for defects/test_runs/deployments
│  ├─ procedures.sql          # SQL funcs for defect leakage & stability
│  └─ sample_data.sql         # Seed data for charts/tests
├─ tests/
│  ├─ api/
│  │  ├─ conftest.py
│  │  ├─ test_health.py
│  │  ├─ test_events_api.py
│  │  └─ schemas/event_schema.json
│  └─ selenium/
│     ├─ test_login_flow.py   # Selenium example (UI skeleton)
│     └─ requirements.txt
├─ scripts/
│  └─ load_sample_data.py     # Loads sample SQL data via psycopg2
├─ infra/
│  ├─ ecs-task-def.json       # ECS task definition (template)
│  └─ rds-setup.md            # RDS creation & connectivity
├─ screenshots/
│  ├─ defect_leakage_trend.png
│  ├─ release_stability.png
│  ├─ ci_pipeline.png
│  ├─ ecs_architecture.png
│  ├─ jira_dashboard_mock.png
│  └─ api_test_report.png
├─ docker-compose.yml
├─ .github/workflows/ci.yml
└─ README.md
```

---

##  Quickstart (Local)

```bash
# 1) Start Postgres + API
docker compose up -d --build

# 2) Initialize DB schema & sample data
docker exec -i qaops-db psql -U postgres -d qaops < /sql/init.sql
docker exec -i qaops-db psql -U postgres -d qaops < /sql/sample_data.sql

# 3) Run tests
docker compose exec api pytest -q

# 4) Visit API docs
open http://localhost:8000/docs
```

> **Note:** Selenium tests are included as a runnable skeleton. Running them
> requires a local WebDriver (e.g., ChromeDriver) and a target UI. See
> `tests/selenium/README.md` for options to point it to a demo UI.

---

##  Quality Gates

- **pytest** for API/contract tests
- **JSON Schema** validation for event payloads
- **SQL metrics** for **Defect Leakage** and **Release Stability**
- **GitHub Actions** blocks merges on test/lint failures

---

##  SQL Workflows (Defect Leakage & Release Stability)

Key tables: `defects`, `test_runs`, `deployments`.  
See `sql/procedures.sql` for functions:

- `fn_defect_leakage(window_days)` → % defects found **after** release vs total
- `fn_release_stability(window_days)` → pass-rate adjusted by post-release incidents

Run them:

```sql
SELECT * FROM fn_defect_leakage(90);
SELECT * FROM fn_release_stability(90);
```

---

##  Deploying to AWS ECS + RDS

- Build & push Docker image (CI does the build)
- Create **RDS PostgreSQL** (see `infra/rds-setup.md`)
- Fill `infra/ecs-task-def.json` with your image, env vars, and secrets
- Create ECS service (Fargate), attach security groups allowing DB access

---

##  Screenshots

All visuals were generated with sample data:

![Defect Leakage Trend](screenshots/defect_leakage_trend.png)  
![Release Stability](screenshots/release_stability.png)  
![CI Pipeline](screenshots/ci_pipeline.png)  
![ECS Architecture](screenshots/ecs_architecture.png)  
![JIRA Dashboard](screenshots/jira_dashboard_mock.png)  
![API Test Report](screenshots/api_test_report.png)



---

##  What’s Included

- Fully dockerized **FastAPI** backend
- **PostgreSQL** schema + sample data + metrics functions
- **pytest** API tests & JSON Schema validation
- **Selenium** test skeleton
- **GitHub Actions** CI workflow
- **ECS/RDS** deployment templates
- **Auto-generated** screenshots for your README/portfolio

---

##  Tech Stack

**Python, FastAPI, Pytest, JSON Schema, Selenium, PostgreSQL, Docker, GitHub Actions, AWS ECS, AWS RDS**

---

##  Environment Variables

The API reads:
- `DATABASE_URL` (e.g., `postgresql+psycopg2://postgres:postgres@db:5432/qaops`)

These are set in `docker-compose.yml` for local usage. For ECS, set in task def.

---

##  License

MIT
