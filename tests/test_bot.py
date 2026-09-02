# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.

"""Tests for the Discord bot core functionality."""
import pytest
import discord
from discord.ext import commands

@pytest.mark.asyncio
async def test_bot_initialization(bot):
    """Test that the bot initializes correctly."""
    assert bot is not None
    assert len(bot.initial_extensions) > 0

@pytest.mark.asyncio
async def test_bot_help_command(bot):
    """Test the help command."""
    # Simulate sending the help command
    await dpytest.message("!help")
    
    # Check that the bot responded
    assert dpytest.verify().message().content()

@pytest.mark.asyncio
async def test_bot_ready_event(bot):
    """Test that the on_ready event works."""
    # Trigger the on_ready event
    await bot.on_ready()
    
    # Check that the bot has an uptime attribute
    assert hasattr(bot, 'uptime')
    assert bot.uptime is not None

# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.
