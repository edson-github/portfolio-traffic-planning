"""
Configurações centralizadas para automação de marketing
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# =====================================================
# PROJECT PATHS
# =====================================================

PROJECT_ROOT = Path(__file__).parent.parent
CONFIG_DIR = PROJECT_ROOT / "config"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
PROMPTS_DIR = PROJECT_ROOT / "prompts"
TEMPLATES_DIR = PROJECT_ROOT / "templates"
GENERATED_DIR = PROJECT_ROOT / "generated"
LOGS_DIR = PROJECT_ROOT / "logs"

# Ensure directories exist
for directory in [GENERATED_DIR, LOGS_DIR]:
    directory.mkdir(exist_ok=True)
    
# Generated content subdirectories
LINKEDIN_DIR = GENERATED_DIR / "linkedin"
TWITTER_DIR = GENERATED_DIR / "twitter"
ARCHIVE_DIR = GENERATED_DIR / "archive"

for directory in [LINKEDIN_DIR, TWITTER_DIR, ARCHIVE_DIR]:
    directory.mkdir(exist_ok=True)

# =====================================================
# API CONFIGURATION
# =====================================================

# Claude API (Anthropic)
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-20250514")
CLAUDE_MAX_TOKENS = int(os.getenv("CLAUDE_MAX_TOKENS", "2000"))
CLAUDE_TEMPERATURE = float(os.getenv("CLAUDE_TEMPERATURE", "0.7"))

# Buffer API
BUFFER_API_KEY = os.getenv("BUFFER_API_KEY")

# Make.com
MAKE_WEBHOOK_URL = os.getenv("MAKE_WEBHOOK_URL")

# Google Services
GOOGLE_ANALYTICS_PROPERTY_ID = os.getenv("GOOGLE_ANALYTICS_PROPERTY_ID")
GOOGLE_SHEET_ID = os.getenv("GOOGLE_SHEET_ID")

# Phantombuster
PHANTOMBUSTER_API_KEY = os.getenv("PHANTOMBUSTER_API_KEY")

# =====================================================
# SITE CONFIGURATION
# =====================================================

SITE_URL = os.getenv("SITE_URL", "https://edson-andrade.com.br")
BLOG_RSS_FEED = os.getenv("BLOG_RSS_FEED", f"{SITE_URL}/feed.xml")

# =====================================================
# SOCIAL MEDIA PROFILES
# =====================================================

LINKEDIN_PROFILE = os.getenv("LINKEDIN_PROFILE", "edson-andrade")
TWITTER_HANDLE = os.getenv("TWITTER_HANDLE", "@edsonandrade")
GITHUB_USERNAME = os.getenv("GITHUB_USERNAME", "edson-andrade")
DEVTO_USERNAME = os.getenv("DEVTO_USERNAME", "edsonandrade")

# =====================================================
# CONTENT SETTINGS
# =====================================================

# Default hashtags
DEFAULT_HASHTAGS_STR = os.getenv("DEFAULT_HASHTAGS", "#DataEngineering,#PostgreSQL,#AWS,#CloudComputing")
DEFAULT_HASHTAGS = [tag.strip() for tag in DEFAULT_HASHTAGS_STR.split(",")]

# Post lengths
POST_LENGTH_LINKEDIN = int(os.getenv("POST_LENGTH_LINKEDIN", "200"))  # words
THREAD_LENGTH_TWITTER = int(os.getenv("THREAD_LENGTH_TWITTER", "8"))  # tweets

# Content formats
SUPPORTED_FORMATS = ["linkedin", "twitter", "devto", "medium", "newsletter"]

# =====================================================
# SCHEDULING
# =====================================================

TIMEZONE = os.getenv("TIMEZONE", "America/Sao_Paulo")

POST_TIMES = {
    "linkedin": os.getenv("POST_TIME_LINKEDIN", "09:00"),
    "twitter": os.getenv("POST_TIME_TWITTER", "10:00"),
    "devto": os.getenv("POST_TIME_DEVTO", "08:00"),
}

# =====================================================
# API RATE LIMITING
# =====================================================

API_RATE_LIMIT_PER_MINUTE = int(os.getenv("API_RATE_LIMIT_PER_MINUTE", "10"))
API_RETRY_ATTEMPTS = int(os.getenv("API_RETRY_ATTEMPTS", "3"))
API_RETRY_DELAY = 2  # seconds

# =====================================================
# LOGGING
# =====================================================

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = LOGS_DIR / os.getenv("LOG_FILE", "automation.log")
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# =====================================================
# AUTHOR INFORMATION
# =====================================================

AUTHOR = {
    "name": "Edson Andrade",
    "title": "Senior Data Engineer @ IBM Cloud",
    "bio": "11+ years building data infrastructure for global enterprises",
    "expertise": ["PostgreSQL", "AWS", "Data Engineering", "ETL Pipelines"],
    "website": SITE_URL,
    "linkedin": f"https://linkedin.com/in/{LINKEDIN_PROFILE}",
    "github": f"https://github.com/{GITHUB_USERNAME}",
}

# =====================================================
# VALIDATION
# =====================================================

def validate_config():
    """
    Valida que configurações críticas estão presentes
    """
    errors = []
    
    if not ANTHROPIC_API_KEY:
        errors.append("❌ ANTHROPIC_API_KEY não configurada")
    
    if not SITE_URL:
        errors.append("❌ SITE_URL não configurado")
    
    if errors:
        print("\n".join(errors))
        print("\n⚠️  Configure o arquivo .env antes de continuar!")
        return False
    
    return True

# =====================================================
# HELPER FUNCTIONS
# =====================================================

def get_prompt_path(prompt_name: str) -> Path:
    """
    Retorna o path completo para um arquivo de prompt
    """
    return PROMPTS_DIR / f"{prompt_name}.md"

def get_generated_path(platform: str, filename: str) -> Path:
    """
    Retorna o path para salvar conteúdo gerado
    """
    platform_dir = GENERATED_DIR / platform
    platform_dir.mkdir(exist_ok=True)
    return platform_dir / filename

# =====================================================
# EXPORT
# =====================================================

__all__ = [
    "ANTHROPIC_API_KEY",
    "CLAUDE_MODEL",
    "CLAUDE_MAX_TOKENS",
    "CLAUDE_TEMPERATURE",
    "SITE_URL",
    "BLOG_RSS_FEED",
    "DEFAULT_HASHTAGS",
    "POST_LENGTH_LINKEDIN",
    "THREAD_LENGTH_TWITTER",
    "AUTHOR",
    "validate_config",
    "get_prompt_path",
    "get_generated_path",
]
