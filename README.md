# Relay — Multi-Agent Workflow Automation

> Project 02 of 3 · AI Engineering Portfolio · [dvenkataraghuvir](https://github.com/dvenkataraghuvir)

Relay orchestrates a team of LLM agents using a LangGraph state machine. Handles complex multi-step tasks end-to-end: triage, policy retrieval (via Atlas), drafting, self-critique, and human-in-the-loop approval before any action with real consequences.

## Architecture

```
Inbound Request
  → Router         — classify intent
  → Triage Agent   — extract structured fields
  → Policy Tool    — calls Atlas RAG for policy context
  → Account Tool   — billing API lookup
  → Draft Agent    — write resolution
  → Critic Agent   — policy + threshold check
  → [HITL Pause]   — state saved to Redis, waits for approval
  → Execute Tool   — issue refund (idempotent)
  → Notify Tool    — email + close ticket
  → OTel trace     → Lens
```

## Stack

| Layer          | Technology                                   |
|----------------|----------------------------------------------|
| Frontend       | Vanilla HTML / CSS / JS (interactive prototype) |
| API            | FastAPI + WebSocket                          |
| Orchestration  | LangGraph 0.2+                               |
| State / Resume | Redis checkpointer                           |
| LLM            | Groq — Llama 3.3 70B (free API)              |
| Tools          | Atlas API · Billing API · Email API          |
| Observability  | OpenTelemetry → Lens (Project 03)            |

## Quickstart

```bash
cp backend/.env.example backend/.env
# Add your GROQ_API_KEY to backend/.env

docker-compose up --build
# Open frontend/index.html in your browser
# Click "Run workflow" to watch the agents work live
```

## Project Structure

```
relay-agentic-workflows/
├── frontend/               # Interactive prototype UI
│   ├── index.html
│   └── assets/ds.css
├── backend/
│   ├── app/
│   │   ├── main.py         # FastAPI entrypoint
│   │   ├── api/            # REST + WebSocket routes
│   │   ├── core/           # LangGraph state machine
│   │   ├── tools/          # Agent tool functions
│   │   └── models/         # Pydantic schemas
│   ├── tests/
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── docker-compose.yml
└── .github/workflows/ci.yml
```

## Related Projects

- [Atlas — Enterprise RAG](https://github.com/dvenkataraghuvir/atlas-enterprise-rag)
- [Lens — LLM Eval & Guardrails](https://github.com/dvenkataraghuvir/lens-llm-eval-guardrails)
