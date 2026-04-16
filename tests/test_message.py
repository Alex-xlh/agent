"""Tests for Message model"""

import pytest
from datetime import datetime
from agent_core.core.message import Message


class TestMessage:
    """Test suite for Message model"""

    def test_create_user_message(self):
        msg = Message("Hello", "user")
        assert msg.content == "Hello"
        assert msg.role == "user"
        assert msg.timestamp is not None

    def test_create_assistant_message(self):
        msg = Message("Hi there", "assistant")
        assert msg.role == "assistant"

    def test_create_system_message(self):
        msg = Message("You are helpful", "system")
        assert msg.role == "system"

    def test_create_tool_message(self):
        msg = Message("Tool result", "tool")
        assert msg.role == "tool"

    def test_timestamp_auto_set(self):
        msg = Message("test", "user")
        assert isinstance(msg.timestamp, datetime)

    def test_metadata_default(self):
        msg = Message("test", "user")
        assert msg.metadata is not None or msg.metadata == {}

    def test_to_dict(self):
        msg = Message("Hello", "user")
        d = msg.to_dict()
        assert d["role"] == "user"
        assert d["content"] == "Hello"
        assert "timestamp" not in d  # to_dict returns OpenAI format

    def test_str_representation(self):
        msg = Message("Hello world", "user")
        s = str(msg)
        assert "user" in s
        assert "Hello world" in s

    def test_custom_timestamp(self):
        ts = datetime(2024, 1, 1, 12, 0, 0)
        msg = Message("test", "user", timestamp=ts)
        assert msg.timestamp == ts
