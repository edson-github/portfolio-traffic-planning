"""
Configuration package for marketing automation
"""

from .settings import (
    ANTHROPIC_API_KEY,
    CLAUDE_MODEL,
    SITE_URL,
    DEFAULT_HASHTAGS,
    validate_config,
)

from .prompts import (
    get_linkedin_prompt,
    get_twitter_prompt,
    get_multiplier_prompt,
)

__all__ = [
    "ANTHROPIC_API_KEY",
    "CLAUDE_MODEL",
    "SITE_URL",
    "DEFAULT_HASHTAGS",
    "validate_config",
    "get_linkedin_prompt",
    "get_twitter_prompt",
    "get_multiplier_prompt",
]
