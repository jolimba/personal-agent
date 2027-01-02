# Personal Agent

A local AI personal agent built with Python and Ollama. The project aims to provide a way to interact with a local language model through natural language and gradually enable it to perform useful tasks, such as managing files and interacting with Git repositories.

The goal is to keep the agent's execution environment local, self-contained, and independent of external AI APIs.

## Quick Start

### Clone the repository

```bash
git clone https://github.com/jolimba/personal-agent.git
cd personal-agent
```

### Download the language model

Start Ollama:

```bash
docker compose up -d ollama
```

Download the model:

```bash
docker compose exec ollama ollama pull qwen2.5:7b-instruct
```

### Run the agent

```bash
docker compose run --rm agent python src/main.py
```

The agent will start an interactive terminal session. Type `exit` or `quit` to close it.

The Ollama service starts automatically when needed through Docker Compose.

### Stop the services

To stop Ollama and remove the running containers:

```bash
docker compose down
```

Downloaded models and persistent Docker volumes are preserved.

## Development

The project uses:

- **Python** for the agent implementation.
- **Ollama** for running local language models.
- **Docker Compose** for managing the execution environment.

These commands work on both Linux and Windows, provided Docker and Docker Compose are installed and configured.

The project is currently under development.
