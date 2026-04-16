"""
Example: Basic usage of SimpleAgent with tools
"""
from dotenv import load_dotenv
from agent_core import SimpleAgent, AgentLLM, ToolRegistry
from agent_core.tools.builtin.calculator import CalculatorTool

def main():
    # Load environment variables from .env file
    load_dotenv()

    # Initialize LLM
    llm = AgentLLM()

    # Create tool registry and register tools
    registry = ToolRegistry()
    registry.register_tool(CalculatorTool())

    # Create a SimpleAgent
    agent = SimpleAgent(
        name="math_assistant",
        llm=llm,
        tool_registry=registry,
        system_prompt="You are a helpful math assistant."
    )

    # Run the agent
    response = agent.run("Calculate 123 * 456 + 789")
    print(f"Agent response: {response}")

if __name__ == "__main__":
    main()
