"""
Example: Using PlanAndSolveAgent for multi-step problem solving
"""
from hello_agents import PlanAndSolveAgent, HelloAgentsLLM, ToolRegistry
from hello_agents.tools.builtin.calculator import CalculatorTool

def main():
    # Initialize LLM
    llm = HelloAgentsLLM()

    # Set up tools
    registry = ToolRegistry()
    registry.register_tool(CalculatorTool())

    # Create a Plan-and-Solve agent
    agent = PlanAndSolveAgent(
        name="planner",
        llm=llm,
        tool_registry=registry,
        system_prompt="You are a systematic problem solver. Break down complex problems into steps."
    )

    # Run with a multi-step problem
    response = agent.run(
        "If a store has 3 products priced at $12.50, $25.99, and $8.75, "
        "what is the total price with a 15% discount applied?"
    )
    print(f"Agent response: {response}")

if __name__ == "__main__":
    main()
