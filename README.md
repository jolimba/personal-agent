# Personal Agent

A local AI personal agent built with Python and Ollama. The project aims to provide a way to interact with a local language model through natural language and gradually enable it to perform useful tasks, such as managing files and interacting with Git repositories.

The goal is to keep the agent's execution environment local, self-contained, and independent of external AI APIs.

## Quick Start

Clone the repository:

```bash
git clone https://github.com/jolimba/personal-agent.git
cd personal-agent
```

Build and start the services:

```bash
docker compose up -d --build
```

Download the language model:

```bash
docker compose exec ollama ollama pull qwen2.5:7b-instruct
```

Run the agent:

```bash
docker compose up agent
```

Stop the services:

```bash
docker compose down
```

These commands work on both Linux and Windows, provided Docker Compose is installed and configured.

The project is currently under development.