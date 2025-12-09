AI Manager Multi-Agent Scaffold
==================================

Services:
- manager (port 8000)
- forecast (port 8001)
- insight (port 8002)
- strategy (port 8003)

Quick start (requires Docker & Docker Compose):
1. cd ai_manager_scaffold
2. docker-compose build
3. docker-compose up

Test the manager fast_insight flow (example payload):
curl -X POST http://localhost:8000/task -H 'Content-Type: application/json' -d '{ \"task_type\": \"fast_insight\", \"payload\": { \"snapshot\": { \"revenue\": 120000, \"expenses\": 90000, \"churn_rate\": 0.06 }, \"history\": [{\"date\":\"2025-01-01\",\"value\":1000},{\"date\":\"2025-02-01\",\"value\":1100},{\"date\":\"2025-03-01\",\"value\":1200}] } }'

Notes:
- The forecast agent uses a lightweight linear regression fallback if Prophet isn't available.
- The Dockerfiles install build-essential; Prophet may require extra system deps on some platforms.
