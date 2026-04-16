"""Tests for Tool Registry"""

import pytest
from agent_core.tools.registry import ToolRegistry
from agent_core.tools.builtin.calculator import CalculatorTool


class TestToolRegistry:
    """Test suite for ToolRegistry"""

    def setup_method(self):
        self.registry = ToolRegistry()

    def test_register_tool(self):
        calc = CalculatorTool()
        self.registry.register_tool(calc)
        assert "python_calculator" in self.registry.list_tools()

    def test_get_tool(self):
        calc = CalculatorTool()
        self.registry.register_tool(calc)
        retrieved = self.registry.get_tool("python_calculator")
        assert retrieved is not None
        assert retrieved.name == "python_calculator"

    def test_get_nonexistent_tool(self):
        result = self.registry.get_tool("nonexistent")
        assert result is None

    def test_execute_tool(self):
        calc = CalculatorTool()
        self.registry.register_tool(calc)
        result = self.registry.execute_tool("python_calculator", "2 + 2")
        assert result == "4"

    def test_execute_nonexistent_tool(self):
        result = self.registry.execute_tool("nonexistent", "test")
        assert "错误" in result or "未找到" in result

    def test_register_function(self):
        def my_func(input_text: str) -> str:
            return f"processed: {input_text}"

        self.registry.register_function("my_tool", "A test tool", my_func)
        assert "my_tool" in self.registry.list_tools()

    def test_execute_function(self):
        def my_func(input_text: str) -> str:
            return f"result: {input_text}"

        self.registry.register_function("my_tool", "A test tool", my_func)
        result = self.registry.execute_tool("my_tool", "hello")
        assert result == "result: hello"

    def test_unregister_tool(self):
        calc = CalculatorTool()
        self.registry.register_tool(calc)
        self.registry.unregister("python_calculator")
        assert "python_calculator" not in self.registry.list_tools()

    def test_tools_description(self):
        calc = CalculatorTool()
        self.registry.register_tool(calc)
        desc = self.registry.get_tools_description()
        assert "python_calculator" in desc

    def test_empty_description(self):
        desc = self.registry.get_tools_description()
        assert desc == "暂无可用工具"

    def test_clear(self):
        calc = CalculatorTool()
        self.registry.register_tool(calc)
        self.registry.clear()
        assert len(self.registry.list_tools()) == 0

    def test_get_all_tools(self):
        calc = CalculatorTool()
        self.registry.register_tool(calc)
        all_tools = self.registry.get_all_tools()
        assert len(all_tools) == 1
        assert all_tools[0].name == "python_calculator"
