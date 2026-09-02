# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.

"""
Production configuration module.

This module provides a secure way to manage configuration for the bot.
Sensitive values should be set via environment variables.
"""
import os
from typing import Set, Dict, Any

class Config:
    """Configuration class for the bot."""
    
    # Bot token (required)
    TOKEN: str = os.getenv("DISCORD_BOT_TOKEN", "")
    
    # Bot settings
    PREFIX: str = os.getenv("BOT_PREFIX", "!")
    OWNER_IDS: Set[int] = {
        int(id_) for id_ in os.getenv("OWNER_IDS", "").split(",") if id_.isdigit()
    }
    
    # Extensions to load
    EXTENSIONS: Set[str] = {
        "cogs.fun",
        "cogs.moderation",
        "cogs.utility"
    }
    
    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = "logs/bot.log"
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    LOG_MAX_SIZE: int = 5 * 1024 * 1024  # 5 MB
    LOG_BACKUP_COUNT: int = 5
    
    # Bot status
    STATUS_MESSAGE: str = f"Type {PREFIX}help for commands!"
    
    # Color constants
    EMBED_COLOR: int = 0x3498db  # Blue
    DEFAULT_EMBED_COLOR: int = 0x3498db  # Blue (alias for backward compatibility)
    ERROR_COLOR: int = 0xe74c3c  # Red
    SUCCESS_COLOR: int = 0x2ecc71  # Green
    WARNING_COLOR: int = 0xf39c12  # Orange
    
    @classmethod
    def validate(cls) -> bool:
        """Validate the configuration."""
        if not cls.TOKEN:
            print("❌ Error: DISCORD_BOT_TOKEN environment variable is required")
            return False
        if not cls.OWNER_IDS:
            print("⚠️  Warning: No owner IDs set. Set OWNER_IDS environment variable")
        return True
    
    @classmethod
    def to_dict(cls) -> Dict[str, Any]:
        """Convert config to dictionary, excluding private attributes."""
        return {
            key: value for key, value in cls.__dict__.items()
            if not key.startswith('_') and key.isupper()
        }

# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.
