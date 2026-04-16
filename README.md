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
├── hello_agents/              # Main package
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
│   │   │   ├── document.py    # Document processing
│   │   │   └── pipeline.py    # RAG pipeline
│   │   ├── storage/           # Storage backends
│   │   │   ├── document_store.py # Document store
│   │   │   ├── neo4j_store.py    # Neo4j graph store
│   │   │   └── qdrant_store.py   # Qdrant vector store
│   │   └── types/             # Memory types
│   │       ├── working.py     # Working memory
│   │       ├── episodic.py    # Episodic memory
│   │       ├── semantic.py    # Semantic memory
│   │       └── perceptual.py  # Perceptual memory
│   └── utils/                 # Utilities
│       ├── helpers.py         # Helper functions
│       ├── logging.py         # Logging configuration
│       └── serialization.py   # Serialization utilities
├── examples/                  # Example scripts
├── setup.py                   # Package setup
├── pyproject.toml             # Build configuration
├── requirements.txt           # Dependencies
└── README.md                  # This file
```

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/Alex-xlh/agent.git
cd agent

# Install dependencies
pip install -r requirements.txt

# Or install as a package
pip install -e .
```

### Configuration

Create a `.env` file in the project root (see `.env.example`):

```env
LLM_MODEL_ID=your-model-name
LLM_API_KEY=your-api-key-here
LLM_BASE_URL=your-api-base-url
```

### Basic Usage

```python
from hello_agents import SimpleAgent, HelloAgentsLLM, ToolRegistry
from hello_agents.tools.builtin.search import SearchTool
from hello_agents.tools.builtin.calculator import CalculatorTool

# Initialize LLM
llm = HelloAgentsLLM()

# Set up tools
registry = ToolRegistry()
registry.register_tool(SearchTool())
registry.register_tool(CalculatorTool())

# Create and run agent
agent = SimpleAgent("assistant", llm, tool_registry=registry)
response = agent.run("What is 42 * 37?")
print(response)
```

### Using ReAct Agent

```python
from hello_agents import ReActAgent, HelloAgentsLLM, ToolRegistry

llm = HelloAgentsLLM()
registry = ToolRegistry()

agent = ReActAgent("researcher", llm, tool_registry=registry)
response = agent.run("Research and summarize the latest AI trends")
print(response)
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
- OpenAI
- DeepSeek
- Local models (via vLLM, Ollama, etc.)
- Any OpenAI-compatible endpoint

## 📝 Acknowledgements

This project is designed and implemented with reference to the [hello-agents](https://github.com/datawhalechina/hello-agents) tutorial by [Datawhale](https://github.com/datawhalechina). Special thanks to the Datawhale community for providing excellent open-source educational resources on AI agent development.

## 👤 Author

- **Alex-xlh** - [GitHub](https://github.com/Alex-xlh)
