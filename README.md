# CX Orchestrator (LangGraph + Ollama + Next.js)

Customer-resolution multi-agent orchestrator with:
- Manager agent routing by customer query
- Delegate agents: sentiment, knowledge base (FAISS RAG), billing, escalation, smalltalk
- FastAPI SSE streaming backend
- Next.js chat UI composed with shadcn-style components
- Optional Langfuse tracing

## Agent orchestration diagram

```mermaid
flowchart LR
    chatUi[Next.jsChatUi] -->|POST /api/chat| uiProxy[NextApiProxy]
    uiProxy -->|POST /chat SSE| fastApi[FastAPI]
    fastApi --> stateGraph[LangGraphStateGraph]

    stateGraph --> manager[ManagerAgent]
    manager -->|route| sentiment[SentimentAgent]
    manager -->|route| kb[KBAgent]
    manager -->|route| billing[BillingAgent]
    manager -->|route| escalation[EscalationAgent]
    manager -->|route| smalltalk[SmalltalkAgent]

    kb --> faiss[(FaissIndex)]
    billing --> billingTools[BillingTools]
    escalation --> ticketTool[TicketTool]

    mistral[(OllamaMistral)] --> manager
    mistral --> sentiment
    mistral --> kb
    mistral --> billing
    mistral --> escalation
    mistral --> smalltalk

    stateGraph -->|astream_events| sseStream[SseEventStream]
    sseStream --> chatUi
    stateGraph --> traceStore[TraceState]
```

## Prerequisites

- Python 3.11+
- Node 18+
- Ollama installed locally

## Run Ollama

```bash
ollama pull mistral
ollama serve
```

## Backend

```bash
cd backend
cp .env.example .env
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API runs at `http://localhost:8000`.

## Frontend

```bash
cd frontend
npm install
npm run dev
```

UI runs at `http://localhost:3000`.

Set `BACKEND_CHAT_URL` if backend is not on `http://localhost:8000/chat`.

## Optional tracing (Langfuse)

Run Langfuse locally and set keys in `backend/.env`.

```bash
docker run -d -p 3001:3000 langfuse/langfuse
```

## Tests and checks

```bash
cd backend
pytest
ruff check .
black --check .
mypy app
```

