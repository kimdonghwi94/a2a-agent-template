# A2A Agent Template

A template for creating A2A protocol-based AI agents for distributed multi-agent systems.

> **Template for Portfolio Project** - Designed for creating Sub Agents in Kim Donghwi's MSA architecture

[한국어 문서](README.ko.md)

## 🎯 Purpose

This template provides a standardized framework for building Sub Agents in a distributed MSA architecture. It allows rapid development of new agents by modifying configuration files while maintaining the proven structure from the base `agent-document-generator` project.

## 🏗️ MSA Architecture Context

```
Portfolio Project MSA (11+ servers)
├── Web Page Server
├── Proxy Server (Security & Queue Management)
├── Host Agent Server (Orchestrator)
├── Sub Agent Servers (multiple) ← This template creates these
│   ├── 4.1 Web Analysis & Page Generation Agent
│   ├── 4.2 RAG + Web Search Q&A Agent
│   └── ... (additional agents from this template)
└── MCP Servers (Model Context Protocol)
    ├── 5.1 Web Page Analysis MCP
    ├── 5.2 Web Page Generation MCP
    └── 5.3 Web Search MCP
```

## 📁 Project Structure

```
a2a-agent-template/
├── src/
│   ├── agent/
│   │   ├── dh_agent.py        # Main AI agent (configurable)
│   │   └── __init__.py
│   ├── executor/
│   │   ├── dh_executor.py     # A2A protocol executor
│   │   └── __init__.py
│   ├── mcp_client/
│   │   ├── mcp_runner_client.py # MCP Runner integration
│   │   └── __init__.py
│   ├── prompts/
│   │   ├── prompts.py         # Prompt management
│   │   ├── general_assistant.txt
│   │   └── __init__.py
│   ├── config.py              # Configuration management
│   ├── __main__.py            # Template-aware entry point
│   └── __init__.py
├── test/                      # Test directory
├── agent.config.json          # 🔧 MAIN CONFIGURATION
├── mcpserver.json             # 🔧 MCP Tools Configuration
├── .env.example               # 🔧 Environment Variables
├── pyproject.toml             # uv build configuration
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- uv package manager
- Google API Key (for Gemini)
- MCP Runner Server (for tool execution)

### 1. Create New Agent

```bash
# Copy template to new agent project
cp -r a2a-agent-template my-web-analysis-agent
cd my-web-analysis-agent
```

### 2. Install Dependencies with uv

```bash
# Install dependencies
uv sync

# Or install in development mode
uv sync --dev
```

### 3. Configure Your Agent

Edit `agent.config.json`:

```json
{
  "agent": {
    "name": "Web Analysis Agent",
    "description": "Analyzes web pages and generates content",
    "version": "1.0.0"
  },
  "skills": [
    {
      "id": "web_analysis",
      "name": "Web Analysis",
      "description": "Analyze web page content and structure",
      "tags": ["web", "analysis", "content"]
    }
  ],
  "deployment": {
    "url": "https://my-web-agent.vercel.app/",
    "redirect_url": "https://my-portfolio.github.io/"
  }
}
```

### 4. Set Environment Variables

```bash
cp .env.example .env
# Edit .env with your API keys
```

Required variables:
```env
GOOGLE_API_KEY=your_google_gemini_api_key
MCP_RUNNER_URL=https://mcp-host-runner.onrender.com
```

### 5. Configure MCP Tools (Optional)

Edit `mcpserver.json`:

```json
{
  "mcpServers": {
    "web-analyzer-mcp": {
      "command": "npx",
      "args": ["-y", "@kimdonghwi94/web-analyzer-mcp"]
    }
  }
}
```

### 6. Run Your Agent

```bash
# Run with uv
uv run python -m src

# Or activate virtual environment
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows
python -m src
```

Your agent will be available at `http://localhost:8000`

## 🔧 Configuration Points

### Essential Files to Modify:

1. **`agent.config.json`** - Main agent configuration
   - Agent name, description, version
   - Skills and capabilities
   - Deployment URLs

2. **`mcpserver.json`** - MCP tools configuration
   - Add/remove MCP servers
   - Configure tool parameters

3. **`.env`** - Environment variables
   - API keys (Google Gemini)
   - Server configuration
   - MCP Runner URL

4. **`src/prompts/`** - AI behavior (optional)
   - Customize system prompts
   - Add task-specific prompts

## 📝 Creating Specific Agents

### 4.1 Web Analysis & Page Generation Agent

```json
{
  "agent": {
    "name": "Web Analysis Agent",
    "description": "Analyzes web pages and generates HTML/Markdown content"
  },
  "skills": [
    {
      "id": "web_page_analysis",
      "name": "Web Page Analysis",
      "description": "Deep analysis of web page content, structure, and metadata"
    },
    {
      "id": "content_generation", 
      "name": "Content Generation",
      "description": "Generate HTML and Markdown from analyzed content"
    }
  ]
}
```

### 4.2 RAG + Web Search Q&A Agent

```json
{
  "agent": {
    "name": "RAG QA Agent",
    "description": "Provides intelligent answers using RAG and web search"
  },
  "skills": [
    {
      "id": "rag_retrieval",
      "name": "RAG Retrieval",
      "description": "Retrieve relevant information using RAG techniques"
    },
    {
      "id": "web_search_qa",
      "name": "Web Search Q&A", 
      "description": "Answer questions using real-time web search"
    }
  ]
}
```

## 🔌 MCP Integration

The template includes full MCP Runner integration:

- **Automatic tool discovery** from MCP Runner server
- **AI-driven tool selection** based on query analysis
- **Error handling** with graceful fallback to LLM
- **Session management** for efficient tool usage

## 🌐 A2A Protocol Features

- **Standard agent card** format for agent discovery
- **Skill-based** capability declaration
- **Streaming responses** for real-time interaction
- **Compatible** with distributed A2A ecosystem

## 🛠️ Development with uv

### Building

```bash
# Build package
uv build

# Install in development mode
uv sync --dev

# Run tests
uv run pytest

# Format code
uv run black src/
uv run ruff check src/
```

### Adding Dependencies

```bash
# Add runtime dependency
uv add package-name

# Add development dependency  
uv add --dev package-name

# Update dependencies
uv sync
```

## 🧪 Testing Your Agent

```bash
# Test agent initialization
uv run python -c "
import asyncio
from src.agent.dh_agent import DhAgent

async def test():
    agent = DhAgent('Test Agent', 'Test Description')
    await agent.initialize()
    print(f'✅ Agent ready: {agent.agent_name}')

asyncio.run(test())
"
```

## 📦 Deployment

1. Configure deployment URL in `agent.config.json`
2. Deploy to Vercel/Railway/Render
3. Set environment variables on platform
4. Ensure MCP Runner server is accessible

## 🎨 Advanced Customization

### Custom Agent Logic

For behavior beyond configuration:
1. Edit `src/agent/dh_agent.py`
2. Modify `src/prompts/prompts.py`
3. Add custom prompt files in `src/prompts/`

### Custom Executor

For advanced A2A integration:
1. Create new executor in `src/executor/`
2. Update imports in `src/__main__.py`

## 📚 Template Architecture

This template maintains the proven architecture from the base project:

- ✅ **A2A Protocol Integration** - Standard agent communication
- ✅ **MCP Runner Support** - Scalable tool execution
- ✅ **Google Gemini AI** - Advanced language model
- ✅ **Configuration-driven** - Easy customization
- ✅ **Production-ready** - Robust error handling

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

MIT License - Use freely for your portfolio and commercial projects

## 👨‍💻 Author

**Kim Donghwi**

---

**Template Version:** 1.0.0  
**Based on:** agent-document-generator v2.1.0  
**Built with:** uv, A2A Protocol, Google Gemini, MCP Runner

*Create powerful AI agents with just configuration changes* ⚡