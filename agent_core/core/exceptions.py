"""异常体系"""

class AgentFrameworkException(Exception):
    """Agent Framework基础异常类"""
    pass

class LLMException(AgentFrameworkException):
    """LLM相关异常"""
    pass

class AgentException(AgentFrameworkException):
    """Agent相关异常"""
    pass

class ConfigException(AgentFrameworkException):
    """配置相关异常"""
    pass

class ToolException(AgentFrameworkException):
    """工具相关异常"""
    pass
