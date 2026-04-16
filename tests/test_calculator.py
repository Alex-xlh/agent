"""Tests for Calculator Tool"""

import pytest
from agent_core.tools.builtin.calculator import CalculatorTool, calculate


class TestCalculatorTool:
    """Test suite for CalculatorTool"""

    def setup_method(self):
        self.calc = CalculatorTool()

    def test_basic_addition(self):
        result = self.calc.run({"input": "2 + 3"})
        assert result == "5"

    def test_basic_subtraction(self):
        result = self.calc.run({"input": "10 - 4"})
        assert result == "6"

    def test_multiplication(self):
        result = self.calc.run({"input": "6 * 7"})
        assert result == "42"

    def test_division(self):
        result = self.calc.run({"input": "15 / 3"})
        assert result == "5.0"

    def test_complex_expression(self):
        result = self.calc.run({"input": "2 + 3 * 4"})
        assert result == "14"

    def test_power(self):
        result = self.calc.run({"input": "2 ** 10"})
        assert result == "1024"

    def test_sqrt_function(self):
        result = self.calc.run({"input": "sqrt(16)"})
        assert result == "4.0"

    def test_empty_expression(self):
        result = self.calc.run({"input": ""})
        assert "错误" in result or "empty" in result.lower()

    def test_invalid_expression(self):
        result = self.calc.run({"input": "invalid_expr"})
        assert "失败" in result or "error" in result.lower()

    def test_convenience_function(self):
        result = calculate("3 + 4")
        assert result == "7"

    def test_parameter_name_expression(self):
        """Test that 'expression' parameter also works"""
        result = self.calc.run({"expression": "5 + 5"})
        assert result == "10"

    def test_get_parameters(self):
        params = self.calc.get_parameters()
        assert len(params) >= 1
        assert params[0].name == "input"

    def test_tool_name(self):
        assert self.calc.name == "python_calculator"

    def test_tool_description(self):
        assert len(self.calc.description) > 0
