"""
Example: Using ReActAgent for complex reasoning tasks
"""
from hello_agents import ReActAgent, HelloAgentsLLM, ToolRegistry
from hello_agents.tools.builtin.search import SearchTool
from hello_agents.tools.builtin.calculator import CalculatorTool

def main():
    # Initialize LLM
    llm = HelloAgentsLLM()

    # Register multiple tools
    registry = ToolRegistry()
    registry.register_tool(SearchTool())
    registry.register_tool(CalculatorTool())

    # Create a ReAct agent
    agent = ReActAgent(
        name="researcher",
        llm=llm,
        tool_registry=registry,
        system_prompt="You are a research assistant. Use tools to find information and perform calculations."
    )

    # Run with a complex query
    response = agent.run("What are the key differences between ReAct and Chain-of-Thought prompting?")
    print(f"Agent response: {response}")

if __name__ == "__main__":
    main()
