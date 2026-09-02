# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.

import discord
from discord.ext import commands
from discord import app_commands
from typing import Optional

from config import Config

class Moderation(commands.Cog):
    """Moderation commands for the bot."""
    
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.logger = bot.logger.getChild("moderation")
    
    @commands.hybrid_command(name="kick", description="Kick a member from the server.")
    @commands.has_permissions(kick_members=True)
    @app_commands.describe(
        member="The member to kick",
        reason="Reason for the kick"
    )
    async def kick(self, ctx: commands.Context, member: discord.Member, *, reason: str = "No reason provided"):
        """Kick a member from the server."""
        if member == ctx.author:
            embed = discord.Embed(
                title="❌ Error",
                description="You cannot kick yourself!",
                color=Config.ERROR_COLOR
            )
            return await ctx.send(embed=embed)
            
        if member.top_role >= ctx.author.top_role and ctx.author != ctx.guild.owner:
            embed = discord.Embed(
                title="❌ Error",
                description="You cannot kick someone with a role equal to or higher than yours!",
                color=Config.ERROR_COLOR
            )
            return await ctx.send(embed=embed)
        
        try:
            await member.kick(reason=f"{ctx.author} (ID: {ctx.author.id}): {reason}")
            
            embed = discord.Embed(
                title="✅ Member Kicked",
                description=f"{member.mention} has been kicked from the server.",
                color=Config.SUCCESS_COLOR
            )
            embed.add_field(name="Reason", value=reason, inline=False)
            embed.add_field(name="Moderator", value=ctx.author.mention, inline=False)
            
            await ctx.send(embed=embed)
            self.logger.info(f"{member} was kicked by {ctx.author} for: {reason}")
            
        except discord.Forbidden:
            embed = discord.Embed(
                title="❌ Error",
                description="I don't have permission to kick members!",
                color=Config.ERROR_COLOR
            )
            await ctx.send(embed=embed)
        except Exception as e:
            self.logger.error(f"Error kicking member: {e}")
            embed = discord.Embed(
                title="❌ Error",
                description="An error occurred while trying to kick that member.",
                color=Config.ERROR_COLOR
            )
            await ctx.send(embed=embed)
    
    @commands.hybrid_command(name="ban", description="Ban a member from the server.")
    @commands.has_permissions(ban_members=True)
    @app_commands.describe(
        member="The member to ban",
        reason="Reason for the ban"
    )
    async def ban(self, ctx: commands.Context, member: discord.Member, *, reason: str = "No reason provided"):
        """Ban a member from the server."""
        if member == ctx.author:
            embed = discord.Embed(
                title="❌ Error",
                description="You cannot ban yourself!",
                color=Config.ERROR_COLOR
            )
            return await ctx.send(embed=embed)
            
        if member.top_role >= ctx.author.top_role and ctx.author != ctx.guild.owner:
            embed = discord.Embed(
                title="❌ Error",
                description="You cannot ban someone with a role equal to or higher than yours!",
                color=Config.ERROR_COLOR
            )
            return await ctx.send(embed=embed)
        
        try:
            await member.ban(reason=f"{ctx.author} (ID: {ctx.author.id}): {reason}", delete_message_days=0)
            
            embed = discord.Embed(
                title="✅ Member Banned",
                description=f"{member.mention} has been banned from the server.",
                color=Config.SUCCESS_COLOR
            )
            embed.add_field(name="Reason", value=reason, inline=False)
            embed.add_field(name="Moderator", value=ctx.author.mention, inline=False)
            
            await ctx.send(embed=embed)
            self.logger.info(f"{member} was banned by {ctx.author} for: {reason}")
            
        except discord.Forbidden:
            embed = discord.Embed(
                title="❌ Error",
                description="I don't have permission to ban that member!",
                color=Config.ERROR_COLOR
            )
            await ctx.send(embed=embed)
        except Exception as e:
            self.logger.error(f"Error banning member: {e}")
            embed = discord.Embed(
                title="❌ Error",
                description="An error occurred while trying to ban that member.",
                color=Config.ERROR_COLOR
            )
            await ctx.send(embed=embed)
    
    @commands.hybrid_command(name="purge", description="Delete a number of messages.")
    @commands.has_permissions(manage_messages=True)
    @app_commands.describe(
        amount="Number of messages to delete (1-100)",
        member="Only delete messages from this member"
    )
    async def purge(self, ctx: commands.Context, amount: int, member: Optional[discord.Member] = None):
        """Delete a number of messages from the channel."""
        if amount < 1 or amount > 100:
            embed = discord.Embed(
                title="❌ Error",
                description="Please provide a number between 1 and 100.",
                color=Config.ERROR_COLOR
            )
            return await ctx.send(embed=embed, ephemeral=True)
        
        def check(msg):
            return member is None or msg.author == member
        
        try:
            deleted = await ctx.channel.purge(limit=amount + 1, check=check)
            message = await ctx.send(
                embed=discord.Embed(
                    title="✅ Messages Deleted",
                    description=f"Successfully deleted {len(deleted) - 1} messages.",
                    color=Config.SUCCESS_COLOR
                )
            )
            await message.delete(delay=5)
            self.logger.info(f"{len(deleted) - 1} messages were purged by {ctx.author}")
            
        except Exception as e:
            self.logger.error(f"Error purging messages: {e}")
            embed = discord.Embed(
                title="❌ Error",
                description="An error occurred while trying to delete messages.",
                color=Config.ERROR_COLOR
            )
            await ctx.send(embed=embed, ephemeral=True)

async def setup(bot: commands.Bot) -> None:
    """Load the Moderation cog."""
    await bot.add_cog(Moderation(bot))

# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.
