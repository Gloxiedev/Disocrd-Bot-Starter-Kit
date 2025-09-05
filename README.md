# Discord Bot Starter Kit 🚀

[![Python](https://img.shields.io/badge/python-3.10%2B-blue?style=for-the-badge)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](LICENSE)
[![Contributions](https://img.shields.io/badge/contributions-welcome-orange?style=for-the-badge)](CONTRIBUTING.md)

A production-ready Discord bot template with modern Python features, best practices, and easy customization.

## ✨ Features

- 🏗️ Modular design with Cogs
- 🔒 Secure configuration management
- 📝 Comprehensive logging
- 🚀 Easy deployment
- 🧪 Testing setup included
- 📊 Built-in error handling
- ⚡ Asynchronous by default

## 🚀 Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/Gloxiedev/discord-bot-starter.git
   cd discord-bot-starter
   ```
   
   > ⚠️ **Note**: Replace `Gloxiedev` with your GitHub username if you forked this repository.

2. **Set up a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure the bot**
   - For testing, you can hardcode your bot token directly in `bot.py`
   - For production, use environment variables (copy `.env.example` to `.env` and fill in your values)

5. **Run the bot**
   ```bash
   python bot.py
   ```

## 🔧 Configuration

### For Testing (Quick Start)
Hardcode your token in `bot.py`:

```python
bot.run("your_bot_token_here")
```

### For Production (Recommended)
Use environment variables by creating a `.env` file:

```ini
# Required
DISCORD_BOT_TOKEN=your_bot_token_here

# Optional
BOT_PREFIX=!
OWNER_IDS=1234567890,0987654321
LOG_LEVEL=INFO
```

## 🗂️ Project Structure

```
discord-bot-starter/
├── cogs/               # Bot command modules
│   ├── __init__.py     # Required for Python package
│   ├── fun.py          # Fun commands
│   ├── moderation.py   # Moderation commands
│   └── utility.py      # Utility commands
├── config/             # Configuration files
│   └── __init__.py     # Bot configuration
├── tests/              # Test files
│   ├── __init__.py
│   ├── conftest.py
│   └── test_bot.py
├── .env.example        # Example environment variables
├── .gitignore
├── bot.py              # Main bot file
├── CONTRIBUTING.md     # Contribution guidelines
├── LICENSE             # MIT License
├── README.md           # This file
├── requirements.txt    # Python dependencies
└── setup.py           # Package setup file
```

## 🧩 Extending the Bot

### Adding New Commands

1. Create a new file in the `cogs` directory (e.g., `cogs/example.py`)
2. Create a class that inherits from `commands.Cog`
3. Add your commands as methods
4. Add the cog to `config/__init__.py` under `EXTENSIONS`

### Example Cog

Create a new file at `cogs/example.py` with the following content:

```python
import discord
from discord.ext import commands

class Example(commands.Cog):
    """Example cog with sample commands."""
    
    def __init__(self, bot):
        self.bot = bot
        self.logger = bot.logger.getChild("example")

    @commands.command(name="hello")
    async def hello(self, ctx):
        """Say hello to the bot!"""
        try:
            await ctx.send(f"👋 Hello {ctx.author.mention}!")
            self.logger.info(f"Hello command used by {ctx.author}")
        except Exception as e:
            self.logger.error(f"Error in hello command: {e}")
            await ctx.send("❌ An error occurred while processing your request.")

async def setup(bot):
    """Add the cog to the bot."""
    await bot.add_cog(Example(bot))
```

Then add your new cog to `config/__init__.py`:

```python
EXTENSIONS = [
    "cogs.fun",
    "cogs.moderation",
    "cogs.utility",
    "cogs.example"  # Add this line
]
```

## 🧪 Testing

Run the test suite with:

```bash
pytest
```

## 🛠️ Development

### Code Formatting

We use `black` and `isort` for consistent code formatting:

```bash
# Auto-format code
black .

# Sort imports
isort .
```

### Testing Guidelines

- Write tests for new features in the `tests/` directory
- Follow the existing test patterns in `test_bot.py`
- Ensure tests cover both success and error cases
- Run tests before submitting a pull request

## 🤝 Contributing

Contributions are welcome! Please read our [Contributing Guidelines](CONTRIBUTING.md) for details on how to submit pull requests, report issues, or suggest new features.

## 📝 License

This project is licensed under the [MIT License](LICENSE).
