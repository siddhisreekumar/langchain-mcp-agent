# 🤖🔗 LangChain MCP Multi-Tool Agent

An AI agent built with **LangChain** and the **Model Context Protocol (MCP)** that dynamically orchestrates multiple external tool servers—handling mathematical computations, real-time weather lookups, and live web search through a unified agentic workflow.

---

## 🛠️ Architecture & Project Structure

- `main.py` — LangChain MCP client & agent orchestrator that connects to tool servers and routes user queries
- `mathserver.py` — MCP server exposing mathematical calculation tools
- `weather.py` — MCP server providing weather data retrieval tools
- `websearch.py` — MCP server enabling live web search capabilities
- `pyproject.toml` & `uv.lock` — Project metadata and deterministic dependency lockfile (`uv`)
- `requirements.txt` — Standard pip dependency list

---

## ⚙️ Setup & Running Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/siddhisreekumar/langchain-mcp-agent.git
