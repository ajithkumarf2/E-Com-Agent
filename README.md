# E-Commerce Customer Support Agent

Planning repository for an AI-assisted customer support system for an online store. The project documents a proposed multi-agent workflow for order questions, policy lookup, and refund requests that need human review.

> **Project status:** Documentation and dependency setup only. The application described in the design documents has not been implemented in this checkout. There is currently no API server, chat interface, database schema, seed data, or runnable agent workflow.

## Project documents

- [Customer support system guide](src/docs/Enterprise_Multi_Agent_Customer_Support_Doc.md) — goals, components, and design concepts.
- [Implementation order](src/docs/Enterprise_Multi_Agent_Implementation_Order.md) — proposed implementation phases and files.
- [Architecture diagram](src/docs/Enterprise%20Multi-Agent%20Support%20Architecture.png)
- [System illustration](src/docs/Enterprise%20Multi-Agent%20Customer%20Support%20System.png)

## Proposed system

The design describes a support assistant that would route customer requests to specialized components:

1. A supervisor classifies a request and selects a workflow.
2. An order component looks up order information in PostgreSQL.
3. A policy component retrieves relevant policies using embeddings and a vector database.
4. A refund workflow can pause for a human decision.
5. An answer component responds using the retrieved order, policy, and conversation context.

The planned stack in `requirements.txt` includes FastAPI, LangGraph, AWS Bedrock integrations, Pinecone, PostgreSQL, NeMo Guardrails, and GlassFlow Rius. These dependencies describe the intended implementation; their presence in the dependency list does not mean those integrations are configured or working yet.

## Repository layout

```text
.
├── README.md
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── src/
    └── docs/
        ├── Enterprise_Multi_Agent_Customer_Support_Doc.md
        ├── Enterprise_Multi_Agent_Implementation_Order.md
        ├── Enterprise Multi-Agent Support Architecture.png
        └── Enterprise Multi-Agent Customer Support System.png
```

## Requirements

- Python 3.12 or later
- `uv` or `pip` for installing the listed Python dependencies

External services such as AWS Bedrock, Pinecone, and PostgreSQL are part of the proposed design. They are not currently needed to read these documents, and this repository does not yet provide an application that connects to them.

## Set up the development environment

Clone the repository and enter its directory, then create and activate a virtual environment:

```bash
git clone <repository-url>
cd <repository-directory>
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Or on macOS/Linux:

```bash
source .venv/bin/activate
```

Install the dependencies listed in `requirements.txt`:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

With `uv`, create an environment and install the listed dependencies:

```bash
uv venv
uv pip install --python .venv -r requirements.txt
```

## Running

There is no application entry point to run yet. In particular, commands such as `uvicorn app.main:app` and `e-com-agent` are not currently usable because the corresponding application modules have not been added. Follow the implementation plan linked above when building the application.

## Configuration and secrets

No runtime configuration is currently consumed by application code. When implementation begins, keep credentials in environment variables or a local, untracked `.env` file. Do not commit AWS credentials, database passwords, API keys, or customer data.

## Contributing

For now, contributions can improve the design documents, project metadata, or begin implementing a phase from the implementation order. Update this README as executable functionality is added so setup and run instructions remain accurate.

## License

No `LICENSE` file is currently present, so the repository does not yet declare a license. Add a license file before redistributing the project or accepting contributions under a specific license.
