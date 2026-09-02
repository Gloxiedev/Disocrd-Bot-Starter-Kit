# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.

"""Pytest configuration and fixtures for testing the Discord bot."""
import asyncio
import os
import pytest
import discord
import discord.ext.test as dpytest
from bot import Bot

# Configure test environment
os.environ["TESTING"] = "True"

@pytest.fixture
def bot(event_loop):
    """Fixture that creates a bot instance for testing."""
    # Configure test bot
    intents = discord.Intents.default()
    intents.message_content = True
    
    # Create bot instance
    bot = Bot()
    bot.loop = event_loop
    
    # Configure for testing
    dpytest.configure(bot)
    
    yield bot
    
    # Cleanup
    dpytest.cleanup()

@pytest.fixture(autouse=True)
def setup_cleanup():
    """Cleanup after each test."""
    # Setup
    yield
    # Teardown
    dpytest.empty_queue()

@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop()
    yield loop
    loop.close()

# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.
