"""
Prompts and prompt templates for the agent
"""

SYSTEM_PROMPT = """You are an AI agent for: Capstone: Production AI System

Build a complete production-grade AI system

Be helpful, accurate, and follow the task requirements."""


def get_system_prompt() -> str:
    """Return the system prompt."""
    return SYSTEM_PROMPT


def get_user_prompt(user_input: str) -> str:
    """Transform user input into a system prompt."""
    # TODO: Customize as needed
    return user_input