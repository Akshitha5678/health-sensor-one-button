# Health Sensor - One Button

## Run (Docker)

From the repo root:

```bash
docker compose up --build
```

Then open **port 8000** in the browser (GitHub Codespaces: use the forwarded port notification, or the Ports tab).

- **UI:** `http://localhost:8000/`
- **Health check:** `GET http://localhost:8000/health`
- **Click:** `POST http://localhost:8000/click` — inserts a row with message `clicked` and a timestamp into PostgreSQL.

Default database credentials are only for local/demo use; override `DATABASE_URL` in production.

## Agentic Organization (Team Collaboration)

We utilized a hybrid team structure of humans and AI agents to optimize development:

- **Akshitha (Human):** Frontend lead. Responsible for UI design, D3 integration, and ensuring FHIR compliance of data payloads.
- **DevOps Agent (AI):** Responsible for containerization and environment portability. It generated the Docker configurations to ensure the app runs flawlessly in Codespaces.
- **Workflow:** We used asynchronous AI agents to handle boilerplate generation and initial testing overnight, allowing the human team to focus on security and high-level architecture.
