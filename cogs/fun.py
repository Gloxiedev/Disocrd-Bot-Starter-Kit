# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.

import random
import discord
from discord.ext import commands
from discord import app_commands
from typing import Optional

from config import Config

class Fun(commands.Cog):
    """Fun commands for the bot."""
    
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.logger = bot.logger.getChild("fun")
        self._8ball_responses = [
            "It is certain.",
            "It is decidedly so.",
            "Without a doubt.",
            "Yes - definitely.",
            "You may rely on it.",
            "As I see it, yes.",
            "Most likely.",
            "Outlook good.",
            "Yes.",
            "Signs point to yes.",
            "Reply hazy, try again.",
            "Ask again later.",
            "Better not tell you now.",
            "Cannot predict now.",
            "Concentrate and ask again.",
            "Don't count on it.",
            "My reply is no.",
            "My sources say no.",
            "Outlook not so good.",
            "Very doubtful."
        ]
    
    @commands.hybrid_command(name="ping", description="Check the bot's latency.")
    async def ping(self, ctx: commands.Context):
        """Check the bot's latency."""
        latency = round(self.bot.latency * 1000)  # Convert to ms
        embed = discord.Embed(
            title="🏓 Pong!",
            description=f"Bot latency: {latency}ms",
            color=Config.EMBED_COLOR
        )
        await ctx.send(embed=embed)
    
    @commands.hybrid_command(name="8ball", description="Ask the magic 8-ball a question.")
    @app_commands.describe(question="Your yes/no question for the magic 8-ball")
    async def eight_ball(self, ctx: commands.Context, *, question: str):
        """Ask the magic 8-ball a question."""
        if not question.endswith('?'):
            question += '?'
            
        response = random.choice(self._8ball_responses)
        
        embed = discord.Embed(
            title="🎱 Magic 8-Ball",
            color=Config.EMBED_COLOR
        )
        embed.add_field(name="Question", value=question, inline=False)
        embed.add_field(name="Answer", value=response, inline=False)
        
        await ctx.send(embed=embed)
    
    @commands.hybrid_command(name="joke", description="Tells a random joke.")
    async def joke(self, ctx: commands.Context):
        """Tell a random joke."""
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Did you hear about the mathematician who's afraid of negative numbers? He'll stop at nothing to avoid them.",
            "Why don't skeletons fight each other? They don't have the guts.",
            "I'm reading a book about anti-gravity. It's impossible to put down!",
            "Why did the scarecrow win an award? Because he was outstanding in his field!"
        ]
        
        embed = discord.Embed(
            title="🎭 Joke",
            description=random.choice(jokes),
            color=Config.EMBED_COLOR
        )
        
        await ctx.send(embed=embed)

async def setup(bot: commands.Bot) -> None:
    """Load the Fun cog."""
    await bot.add_cog(Fun(bot))

# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.
