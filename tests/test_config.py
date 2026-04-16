"""Tests for Config model"""

import pytest
import os
from agent_core.core.config import Config


class TestConfig:
    """Test suite for Config"""

    def test_default_config(self):
        config = Config()
        assert config.default_model == "gpt-3.5-turbo"
        assert config.temperature == 0.7
        assert config.debug is False
        assert config.log_level == "INFO"
        assert config.max_history_length == 100

    def test_custom_config(self):
        config = Config(
            default_model="qwen-plus",
            temperature=0.5,
            debug=True,
            max_tokens=1000
        )
        assert config.default_model == "qwen-plus"
        assert config.temperature == 0.5
        assert config.debug is True
        assert config.max_tokens == 1000

    def test_to_dict(self):
        config = Config()
        d = config.to_dict()
        assert isinstance(d, dict)
        assert "default_model" in d
        assert "temperature" in d
        assert d["debug"] is False

    def test_from_env(self, monkeypatch):
        monkeypatch.setenv("DEBUG", "true")
        monkeypatch.setenv("LOG_LEVEL", "DEBUG")
        monkeypatch.setenv("TEMPERATURE", "0.3")
        
        config = Config.from_env()
        assert config.debug is True
        assert config.log_level == "DEBUG"
        assert config.temperature == 0.3
