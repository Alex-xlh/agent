# 🤖 Agent - Multi-Agent Framework

A flexible and extensible multi-agent framework built on top of OpenAI's native API. This project is designed and implemented with reference to the [hello-agents](https://github.com/datawhalechina/hello-agents) tutorial by Datawhale.

## ✨ Features

- **Multiple Agent Paradigms**: SimpleAgent, ReActAgent, ReflectionAgent, PlanAndSolveAgent
- **Tool System**: Extensible tool registry with built-in tools (Search, Calculator, Memory, RAG)
- **Memory System**: Multi-type memory (Working, Episodic, Semantic, Perceptual) with vector storage support
- **RAG Pipeline**: Document processing, embedding, and retrieval-augmented generation
- **LLM Abstraction**: Unified LLM interface supporting OpenAI-compatible APIs
- **Async Execution**: Asynchronous tool execution for improved performance
- **Tool Chaining**: Chain multiple tools together for complex workflows

## 📁 Project Structure

```
my_agent/
├── agent_core/                # Main package
│   ├── core/                  # Core components
│   │   ├── llm.py             # LLM base class & configuration
│   │   ├── agent.py           # Agent base class
│   │   ├── config.py          # Configuration management
│   │   ├── message.py         # Message model
│   │   ├── exceptions.py      # Custom exceptions
│   │   └── database_config.py # Database configuration
│   ├── agents/                # Agent implementations
│   │   ├── simple_agent.py    # Simple conversational agent
│   │   ├── react_agent.py     # ReAct (Reasoning + Acting) agent
│   │   ├── reflection_agent.py# Self-reflection agent
│   │   └── plan_solve_agent.py# Plan-and-Solve agent
│   ├── tools/                 # Tool system
│   │   ├── registry.py        # Tool registry
│   │   ├── base.py            # Tool base class
│   │   ├── chain.py           # Tool chaining
│   │   ├── async_executor.py  # Async tool executor
│   │   └── builtin/           # Built-in tools
│   │       ├── calculator.py  # Calculator tool
│   │       ├── search.py      # Web search tool
│   │       ├── memory_tool.py # Memory management tool
│   │       └── rag_tool.py    # RAG tool
│   ├── memory/                # Memory system
│   │   ├── base.py            # Memory base class
│   │   ├── embedding.py       # Embedding utilities
│   │   ├── manager.py         # Memory manager
│   │   ├── rag/               # RAG components
│   │   ├── storage/           # Storage backends (Qdrant, Neo4j)
│   │   └── types/             # Memory types (Working, Episodic, Semantic, Perceptual)
│   └── utils/                 # Utilities
├── examples/                  # Example scripts
├── tests/                     # Unit tests
├── pyproject.toml             # Build configuration
├── requirements.txt           # Dependencies
└── README.md
```

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/Alex-xlh/agent.git
cd agent

# Install dependencies
pip install -r requirements.txt

# Or install as editable package
pip install -e .
```

### Configuration

Create a `.env` file in the project root (see `.env.example`):

```env
LLM_MODEL_ID=qwen-plus
LLM_API_KEY=your-api-key-here
LLM_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
```

### Basic Usage

```python
from dotenv import load_dotenv
from agent_core import SimpleAgent, AgentLLM, ToolRegistry
from agent_core.tools.builtin.calculator import CalculatorTool

load_dotenv()

# Initialize LLM
llm = AgentLLM()

# Set up tools
registry = ToolRegistry()
registry.register_tool(CalculatorTool())

# Create and run agent
agent = SimpleAgent("assistant", llm, tool_registry=registry)
response = agent.run("What is 42 * 37?")
print(response)
```

### Using ReAct Agent

```python
from agent_core import ReActAgent, AgentLLM, ToolRegistry
from agent_core.tools.builtin.search import SearchTool

llm = AgentLLM()
registry = ToolRegistry()
registry.register_tool(SearchTool())

agent = ReActAgent("researcher", llm, tool_registry=registry)
response = agent.run("Research and summarize the latest AI trends")
```

## 🏗️ Architecture

### Agent Paradigms

| Agent | Description | Use Case |
|-------|------------|----------|
| **SimpleAgent** | Basic conversational agent with tool calling | General Q&A, simple tasks |
| **ReActAgent** | Reasoning + Acting loop | Complex research tasks |
| **ReflectionAgent** | Self-reflection and improvement | Quality-critical outputs |
| **PlanAndSolveAgent** | Plan first, then execute | Multi-step problem solving |

### Supported LLM Providers

The framework supports any OpenAI-compatible API:
- OpenAI / DeepSeek / Qwen (DashScope) / Kimi (Moonshot)
- ZhipuAI (GLM) / ModelScope
- Local models via Ollama, vLLM, or any compatible endpoint

## 🧪 Testing

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/ -v
```

## 📝 Acknowledgements

This project is designed and implemented with reference to the [hello-agents](https://github.com/datawhalechina/hello-agents) tutorial by [Datawhale](https://github.com/datawhalechina). Special thanks to the Datawhale community for providing excellent open-source educational resources on AI agent development.

## 👤 Author

- **Alex-xlh** - [GitHub](https://github.com/Alex-xlh)
