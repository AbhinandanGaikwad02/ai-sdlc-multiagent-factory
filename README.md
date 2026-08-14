# Automated SDLC Multi-Agent Assembly Line Factory

An advanced, production-grade automated Software Development Life Cycle (SDLC) multi-agent pipeline engine built using **LangGraph**, **LangChain**, and **Gemini 3.5-Flash** (or preferred fallback checkpoints).

## 🚀 Key System Features
* **Stateless Multi-Agent Orchestration**: Connects 5 distinct AI workers (Product Owner, System Architect, Lead Engineer, QA Engineer, DevOps Runner) into a state-managed sequential pipeline.
* **Human-in-the-Loop Verification**: Native compilation checkpoints pause execution right after Agent 2 completes, forcing a human developer approval/rejection track over standard API configurations before code compilation occurs.
* **True State Machine Re-Routing**: Incorporates dynamic conditional routing. If a design document is rejected by a human reviewer, the graph mutates state metrics and rolls backward automatically to Agent 2 for architecture revision based on feedback loops.
* **Automated Isolated DevOps Execution**: Physically generates script buffers onto disk, executes a live `pytest` subprocess engine against application states, translates real terminal stdout streams into markdown telemetry matrices, and scrubs disk workspaces cleanly upon completion.

---

## 📂 Project Directory Architecture
```text
ai-sdlc-assignment/
│
├── .env                  # API Key & Stability Tier Model Identifiers
├── requirements.txt      # Core Production Stack (LangGraph, FastAPI, Pytest)
├── Dockerfile            # Container Architecture Setup instructions
├── .dockerignore         # Excludes massive tracking arrays and local .venv paths
├── main.py               # FastAPI Endpoints, Schema Layouts, & Graph Drivers
│
└── app/
    ├── __init__.py       # Module initialization parameters
    ├── state.py          # Shared State Memory Dictionary layout
    ├── agents.py         # 5 Infallible Specialized Agent Node Prompt instructions
    └── workflow.py       # Graph Topologies, HITL Interrupts, & Conditional Routers
```

---

## 🛠️ Step-by-Step Local Deployment & Operation

### 1. Initialize Virtual Environment & Run Server Natively
```bash
# Activate your Windows virtual environment
.venv\Scripts\activate

# Launch the FastAPI REST Application Server
python main.py
```
Open **`http://localhost:8000/docs`** in your browser to view the green interactive Swagger API dashboard.

### 2. Run an End-to-End Dynamic Workflow
1. Call **`POST /pipeline/start`** passing any unique `thread_id` and custom text requirements. The factory line will generate User Stories and Architecture blueprints, then freeze at the review checkpoint (`"status": "PAUSED_FOR_REVIEW"`).
2. Call **`POST /pipeline/review`** passing `"decision": "approve"`. The engine wakes up, executes code compilation nodes, generates test cases, and registers a localized `pytest` check.
3. Call **`GET /pipeline/download-artifacts/{thread_id}`** to cleanly write all 5 generated markdown, python logic, and verification assets right as physical files on your desktop workspace sidebar.

### 3. Containerized Execution via Docker
To isolate the assembly line within a cloud-ready shipping container layout, execute these commands from your root terminal:
```bash
# Build the application image block
docker build -t ai-sdlc-factory .

# Launch the Container with safe credential and Volume Mount directory attachments
docker run -d -p 8000:8000 -v "%cd%:/app" --env-file .env --name sdlc_pipeline_container ai-sdlc-factory
```
