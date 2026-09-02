# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.

import asyncio
import logging
import logging.handlers
import os
import sys
from typing import Optional, Set

import discord
from discord.ext import commands

# Load environment variables from .env file if it exists
from dotenv import load_dotenv
load_dotenv()

# Import configuration
from config import Config

class Bot(commands.Bot):
    def __init__(self):
        # Enable required intents
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        intents.guilds = True
        
        # Initialize the bot
        super().__init__(
            command_prefix=commands.when_mentioned_or(Config.PREFIX),
            intents=intents,
            owner_ids=Config.OWNER_IDS,
            activity=discord.Game(name=Config.STATUS_MESSAGE),
            status=discord.Status.online
        )
        
        # Initialize attributes
        self.initial_extensions: Set[str] = Config.EXTENSIONS
        self.embed_color = Config.DEFAULT_EMBED_COLOR
        
        # Configure logging
        self.logger = self.setup_logging()
        
    def setup_logging(self) -> logging.Logger:
        """Configure logging for the bot."""
        os.makedirs(os.path.dirname(Config.LOG_FILE), exist_ok=True)
        
        logger = logging.getLogger('discord_bot')
        logger.setLevel(getattr(logging, Config.LOG_LEVEL))
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(logging.Formatter(Config.LOG_FORMAT))
        
        # File handler with rotation
        file_handler = logging.handlers.RotatingFileHandler(
            filename=Config.LOG_FILE,
            encoding='utf-8',
            maxBytes=Config.LOG_MAX_SIZE,
            backupCount=Config.LOG_BACKUP_COUNT
        )
        file_handler.setFormatter(logging.Formatter(Config.LOG_FORMAT))
        
        # Add handlers
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)
        
        return logger
    
    async def setup_hook(self) -> None:
        """Load extensions and prepare the bot."""
        self.logger.info('Loading extensions...')
        for extension in self.initial_extensions:
            try:
                await self.load_extension(extension)
                self.logger.info(f'✅ Loaded extension: {extension}')
            except Exception as e:
                self.logger.error(f'❌ Failed to load extension {extension}: {e}', exc_info=True)
        
        # Sync application commands
        self.logger.info('Syncing application commands...')
        synced = await self.tree.sync()
        self.logger.info(f'Synced {len(synced)} command(s)')

    async def on_ready(self) -> None:
        """Called when the bot is ready."""
        if not hasattr(self, 'uptime'):
            self.uptime = discord.utils.utcnow()
            
        self.logger.info(f'✅ Logged in as {self.user} (ID: {self.user.id})')
        self.logger.info(f'📊 Connected to {len(self.guilds)} guild(s)')
        self.logger.info('🚀 Bot is ready!')
        
        # Update presence
        activity = discord.Activity(
            type=discord.ActivityType.playing,
            name=STATUS_MESSAGE
        )
        await self.change_presence(activity=activity, status=discord.Status.online)

    async def on_command_error(self, context: commands.Context, exception: Exception) -> None:
        """Handle command errors."""
        if isinstance(exception, commands.CommandNotFound):
            return
            
        self.logger.error(f"Error in command '{context.command}': {exception}", exc_info=exception)
        
        if isinstance(exception, commands.MissingPermissions):
            await context.send("❌ You don't have permission to use this command!")
        elif isinstance(exception, commands.BotMissingPermissions):
            await context.send("❌ I don't have permission to do that!")
        elif isinstance(exception, commands.MissingRequiredArgument):
            await context.send(f"❌ Missing required argument: {exception.param.name}")
        else:
            await context.send("❌ An error occurred while executing that command!")

async def main() -> None:
    """Main entry point for the bot."""
    # Initialize the bot first to get logging
    bot = Bot()
    
    try:
        # Validate configuration
        if not Config.validate():
            bot.logger.error("Invalid configuration. Please check your environment variables.")
            sys.exit(1)
        
        bot.logger.info("Starting bot...")
        await bot.start(Config.TOKEN)
    except discord.LoginFailure:
        bot.logger.error("Failed to log in - please check your DISCORD_BOT_TOKEN environment variable")
        sys.exit(1)
    except KeyboardInterrupt:
        bot.logger.info("Shutting down...")
        await bot.close()
    except Exception as e:
        bot.logger.error(f'Fatal error: {e}', exc_info=True)
        await bot.close()
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())

# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.
