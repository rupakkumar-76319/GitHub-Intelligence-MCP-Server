> # Documentation Index
> Fetch the complete documentation index at: https://gofastmcp.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Welcome to FastMCP

> Use this <src="https://docs.github.com/en/rest"/> for searching the GitHub keyword.

> The fast, Pythonic way to build MCP servers, clients, and applications.

> <video autoPlay muted loop playsInline className="rounded-2xl block dark:hidden" src="https://mintcdn.com/fastmcp/-fU9AuXWlaP61Fuq/assets/brand/f-watercolor-waves-4-animated.mp4?fit=max&auto=format&n=-fU9AuXWlaP61Fuq&q=85&s=5eb68c6916a4c338185cae8b742f144d" data-path="assets/brand/f-watercolor-waves-4-animated.mp4"/>

> <video autoPlay muted loop playsInline className="rounded-2xl hidden dark:block" src="https://mintcdn.com/fastmcp/-fU9AuXWlaP61Fuq/assets/brand/f-watercolor-waves-4-dark-animated.mp4?fit=max&auto=format&n=-fU9AuXWlaP61Fuq&q=85&s=aa3158596f22114e69a601d9c68aa8e4" data-path="assets/brand/f-watercolor-waves-4-dark-animated.mp4"/>

**FastMCP is the standard framework for building MCP applications.** The [Model Context Protocol](https://modelcontextprotocol.io/) (MCP) connects LLMs to tools and data. FastMCP gives you everything you need to go from prototype to production — build servers that expose capabilities, connect clients to any MCP service, and give your tools interactive UIs:

```python {1} theme={"theme":{"light":"snazzy-light","dark":"dark-plus"}}
from fastmcp import FastMCP

mcp = FastMCP("Demo 🚀")

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

if __name__ == "__main__":
    mcp.run()
```

## Move Fast and Make Things

The [Model Context Protocol](https://modelcontextprotocol.io/) (MCP) lets you give agents access to your tools and data. But building an effective MCP application is harder than it looks.

FastMCP handles all of it. Declare a tool with a Python function, and the schema, validation, and documentation are generated automatically. Connect to a server with a URL, and transport negotiation, authentication, and protocol lifecycle are managed for you. You focus on your logic, and the MCP part just works: **with FastMCP, best practices are built in.**

**That's why FastMCP is the standard framework for working with MCP.** FastMCP 1.0 was incorporated into the official MCP Python SDK in 2024. Today, the actively maintained standalone project is downloaded a million times a day, and some version of FastMCP powers 70% of MCP servers across all languages.

FastMCP has three pillars:

<CardGroup cols={3}>
  <Card title="Servers" img="https://mintcdn.com/fastmcp/uaPe2cZCul164Sax/assets/images/servers-card.png?fit=max&auto=format&n=uaPe2cZCul164Sax&q=85&s=2cddc3be3355623b1b81024811a9f443" href="/servers/server" width="1194" height="895" data-path="assets/images/servers-card.png">
    Expose tools, resources, and prompts to LLMs.
  </Card>

  <Card title="Apps" img="https://mintcdn.com/fastmcp/uaPe2cZCul164Sax/assets/images/apps-card.png?fit=max&auto=format&n=uaPe2cZCul164Sax&q=85&s=865d32af9c41cf6266a09a8a4fc03fe1" href="/apps/overview" width="1194" height="895" data-path="assets/images/apps-card.png">
    Give your tools interactive UIs rendered directly in the conversation.
  </Card>

  <Card title="Clients" img="https://mintcdn.com/fastmcp/uaPe2cZCul164Sax/assets/images/clients-card.png?fit=max&auto=format&n=uaPe2cZCul164Sax&q=85&s=fbb306d0b3e0858afd1eef7aeacc02cf" href="/clients/client" width="1194" height="895" data-path="assets/images/clients-card.png">
    Connect to any MCP server — local or remote, programmatic or CLI.
  </Card>
</CardGroup>

**[Servers](/servers/server)** wrap your Python functions into MCP-compliant tools, resources, and prompts. **[Clients](/clients/client)** connect to any server with full protocol support. And **[Apps](/apps/overview)** give your tools interactive UIs rendered directly in the conversation.

Ready to build? Start with the [installation guide](/getting-started/installation) or jump straight to the [quickstart](/getting-started/quickstart).

FastMCP is made with 💙 by [Prefect](https://www.prefect.io/).

## Run FastMCP in production with Horizon

FastMCP is the standard way to build MCP servers. **[Prefect Horizon](https://www.prefect.io/horizon?utm_source=gofastmcp\&utm_medium=docs\&utm_campaign=docs_welcome\&utm_content=welcome_body)** is the enterprise MCP gateway for running them safely.

Built by the FastMCP team, Horizon packages the best practices we've learned shipping the world's most popular MCP framework.

Deploy FastMCP servers from GitHub with branch previews and instant rollback. Create a private registry of every MCP your company uses. Secure access with SSO and tool-level RBAC. Get audit logs, observability, and governance across your MCP stack. Remix approved tools into purpose-built endpoints for teams and agents.

Start with FastMCP. [Scale with Horizon →](https://www.prefect.io/horizon?utm_source=gofastmcp\&utm_medium=docs\&utm_campaign=docs_welcome\&utm_content=welcome_cta)

<Tip>
  **This documentation reflects FastMCP's `main` branch**, meaning it always reflects the latest development version. Features are generally marked with version badges (e.g. `New in version: 3.0.0`) to indicate when they were introduced. Note that this may include features that are not yet released.
</Tip>

## LLM-Friendly Docs

The FastMCP documentation is available in multiple LLM-friendly formats:

### MCP Server

The FastMCP docs are accessible via MCP! The server URL is `https://gofastmcp.com/mcp`.

In fact, you can use FastMCP to search the FastMCP docs:

```python theme={"theme":{"light":"snazzy-light","dark":"dark-plus"}}
import asyncio
from fastmcp import Client

async def main():
    async with Client("https://gofastmcp.com/mcp") as client:
        result = await client.call_tool(
            name="search_fast_mcp",
            arguments={"query": "deploy a FastMCP server"}
        )
    print(result)

asyncio.run(main())
```

### Text Formats

The docs are also available in [llms.txt format](https://llmstxt.org/):

* [llms.txt](https://gofastmcp.com/llms.txt) - A sitemap listing all documentation pages
* [llms-full.txt](https://gofastmcp.com/llms-full.txt) - The entire documentation in one file (may exceed context windows)

Any page can be accessed as markdown by appending `.md` to the URL. For example, this page becomes `https://gofastmcp.com/getting-started/welcome.md`.

You can also copy any page as markdown by pressing "Cmd+C" (or "Ctrl+C" on Windows) on your keyboard.

# GitHub Intelligence MCP Server

An MCP-based GitHub intelligence server built with **Python, FastMCP, GitHub REST API, HTTPX, and Claude Desktop**.

The project aims to evolve from a basic GitHub MCP server into an advanced AI-powered repository intelligence platform through five major development stages.

## Project Roadmap

### Stage 1 — GitHub Repository Intelligence

**Current stage**

#### MCP Setup
- [x] Initialize FastMCP server
- [x] Configure server name and instructions
- [x] Integrate GitHub REST API
- [x] Configure environment variables using `.env`

#### Repository Intelligence Tools
- [x] Get repository statistics
- [x] Read repository README files
- [x] Search repositories using keywords
- [x] Find repositories belonging to a user
- [x] Retrieve commit history
- [x] Retrieve repository contributors

#### Issue Intelligence
- [x] Search open issues by keyword
- [x] Search closed issues by keyword
- [x] Create GitHub issues
- [x] Find stale issues

#### Pull Request Intelligence
- [x] Summarize pull requests

#### API Handling and Reliability
- [x] Implement basic HTTP error handling
- [x] Implement basic network exception handling
- [x] Implement pagination in stale issue retrieval
- [x] Implement reusable pagination across applicable tools
- [x] Improve rate-limit handling
- [x] Review timeout consistency across API requests

#### Documentation and Integration
- [x] Create project-specific documentation
- [x] Add dependency requirements file
- [x] Add `.env.example`
- [x] Verify Claude Desktop integration
- [x] Test all MCP tools end to end

### Stage 2 — AI Repository Understanding

- [x] Integrate an LLM
- [x] Analyze pull request changes and diffs
- [x] Explain repository code
- [x] Analyze issues and README content
- [x] Generate repository health insights
- [x] Provide structured recommendations

### Stage 3 — Semantic Repository Intelligence

- [ ] Build repository data ingestion
- [ ] Implement code and document chunking
- [ ] Generate embeddings
- [ ] Integrate vector storage
- [ ] Implement semantic search
- [ ] Implement BM25 keyword retrieval
- [ ] Implement hybrid retrieval
- [ ] Implement Reciprocal Rank Fusion (RRF)

### Stage 4 — Production AI Engineering Platform

- [ ] Build FastAPI integration
- [ ] Implement authentication and authorization
- [ ] Add caching and retry mechanisms
- [ ] Implement monitoring and logging
- [ ] Improve security
- [ ] Add Docker support
- [ ] Optimize performance

### Stage 5 — Enterprise AI Repository Intelligence

- [ ] Integrate LangGraph
- [ ] Implement Agentic RAG
- [ ] Build multi-step repository intelligence workflows
- [ ] Develop advanced AI-powered GitHub analysis
- [ ] Integrate intelligent automation

---

## Current Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| FastMCP | MCP server |
| GitHub REST API | GitHub data access |
| HTTPX | HTTP requests |
| python-dotenv | Environment configuration |
| Claude Desktop | MCP client |

## Project Goal

To build an intelligent GitHub assistant that can retrieve, understand, analyze, and eventually automate repository-related workflows using MCP, LLMs, RAG, and agentic AI.

**Development approach:** Complete each stage progressively while preserving the existing implementation and improving the architecture when appropriate.

Stage 1 — GitHub Repository Intelligence
Your current stage
What to learn	Official documentation
MCP server and tools	FastMCP documentation -- https://docs.github.com/en/rest
GitHub REST API	GitHub REST API guide
Pagination	GitHub pagination -- https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api
Rate limits	GitHub rate limits
Issues and PRs	Issues API · Pull requests API
HTTP requests	HTTPX documentation

Start with GitHub pagination. It explains how to use response Link headers and per_page to retrieve multiple pages. 
GitHub Docs+1

Stage 2 — AI Repository Understanding
What to learn	Documentation
LLM integration	Anthropic API documentation
Tool calling	Anthropic tool use
Structured JSON output	Structured outputs

Focus on prompt engineering, context management, tool calling, and structured responses. 
GitHub+1

Stage 3 — Semantic Repository Intelligence
Important AI/ML learning stage
What to learn	Documentation
RAG fundamentals	LangChain RAG concepts
Chunking	Text splitters
Embeddings	Embedding models
Vector databases	Vector stores
Semantic search	Build a semantic search engine
BM25	BM25 retriever
Hybrid retrieval and RRF	Ensemble retriever

These resources cover document splitting, embedding generation, similarity search, and combining retrieval rankings. 
GitHub+2

Stage 4 — Production AI Engineering
What to learn	Documentation
FastAPI	FastAPI tutorial
Authentication	Security
Testing	Testing
Docker	Docker getting started

Stage 5 — Enterprise AI Repository Intelligence
What to learn	Documentation
LangGraph fundamentals	LangGraph overview
Workflows and agents	Workflows and agents
Agentic RAG	Build a custom RAG agent