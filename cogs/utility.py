# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.

import discord
from discord.ext import commands
from discord import app_commands
from typing import Optional, Dict, List, Tuple
import datetime
from datetime import timezone

from config import Config

class Utility(commands.Cog):
    """Utility commands for the bot."""
    
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.logger = bot.logger.getChild("utility")
        self.bot.remove_command('help')  # Remove default help command

    async def get_command_categories(self) -> Dict[str, List[commands.Command]]:
        """
        Organize commands by their cog categories with optimization.
        Returns:
            Dict[str, List[commands.Command]]: Dictionary of categories and their commands
        """
        categories: Dict[str, List[commands.Command]] = {}
        
        # Use list comprehension for better performance
        visible_commands = [cmd for cmd in self.bot.commands if not cmd.hidden]
        
        # Group commands by category in a single pass
        for cmd in visible_commands:
            category = getattr(cmd.cog, 'qualified_name', 'Other')
            if category not in categories:
                categories[category] = []
            categories[category].append(cmd)
        
        # Sort categories and commands
        return {
            category: sorted(commands, key=lambda x: x.name)
            for category, commands in sorted(categories.items())
            if commands  # Only include non-empty categories
        }

    @commands.cooldown(1, 5, commands.BucketType.user)
    @commands.hybrid_command(name='help', description='Show this help menu')
    async def help_command(self, ctx: commands.Context):
        """
        Show all available commands.
        
        Rate limited to 1 use per 5 seconds per user.
        """
        try:
            # Check if bot has permission to send messages
            if not ctx.channel.permissions_for(ctx.me).send_messages:
                return  # Silently fail if we can't send messages
                
            # Check if bot has permission to embed links
            has_embed_links = ctx.channel.permissions_for(ctx.me).embed_links
            
            # Get command categories
            try:
                categories = await self.get_command_categories()
                if not categories:
                    return await self._send_help_fallback(ctx, "No commands available.", has_embed_links)
            except Exception as e:
                self.logger.error(f"Error getting command categories: {e}")
                return await self._send_help_fallback(ctx, "Failed to load command list.", has_embed_links)
            
            # Create and send embed
            try:
                if has_embed_links:
                    embed = await self._create_help_embed(ctx, categories)
                    await ctx.send(embed=embed)
                else:
                    # Fallback to plain text if no embed permission
                    help_text = self._create_help_text(ctx, categories)
                    await ctx.send(help_text)
                    
            except discord.HTTPException as e:
                self.logger.error(f"Failed to send help message: {e}")
                if e.code == 50035:  # Invalid Form Body
                    return await self._send_help_fallback(ctx, "Failed to format help message.", False)
                raise
                
        except commands.CommandOnCooldown:
            raise  # Let the default cooldown error handler deal with this
            
        except Exception as e:
            self.logger.error(f"Unexpected error in help command: {e}", exc_info=True)
            if ctx.channel.permissions_for(ctx.me).send_messages:
                await ctx.send("❌ An error occurred while processing your request.", delete_after=10)
    
    async def _create_help_embed(self, ctx: commands.Context, categories: Dict[str, List[commands.Command]]) -> discord.Embed:
        """Create the help embed with proper truncation."""
        embed = discord.Embed(
            title=f"{self.bot.user.name} Help Menu",
            color=Config.EMBED_COLOR
        )
        
        # Add bot avatar if available and within size limits
        try:
            if self.bot.user.avatar and len(str(self.bot.user.avatar.url)) < 256:
                embed.set_thumbnail(url=self.bot.user.avatar.url)
        except Exception as e:
            self.logger.warning(f"Failed to set bot avatar: {e}")
        
        # Truncate author name if too long
        author_name = f"Requested by {ctx.author}"
        if len(author_name) > 256:
            author_name = author_name[:253] + "..."
            
        # Set footer with safe truncation
        footer_text = author_name
        footer_icon = ctx.author.display_avatar.url if hasattr(ctx.author.display_avatar, 'url') else None
        
        if footer_icon and len(footer_icon) > 1024:
            footer_icon = None
            
        embed.set_footer(
            text=footer_text,
            icon_url=footer_icon if footer_icon and len(footer_icon) <= 1024 else None
        )
        
        # Add fields with truncation
        for category, cmds in categories.items():
            if not cmds:  # Skip empty categories
                continue
                
            # Truncate category name if too long
            category_name = str(category)[:256]  # Max 256 chars for field name
            
            # Create command list with truncation
            cmd_names = []
            total_length = 0
            max_length = 1024  # Discord's field value limit
            
            for cmd in sorted(cmds, key=lambda x: x.name):
                cmd_str = f'`{cmd.name}` • '
                if total_length + len(cmd_str) > max_length - 3:  # -3 for "..."
                    cmd_names.append("...")
                    break
                cmd_names.append(cmd_str)
                total_length += len(cmd_str)
            
            if cmd_names:
                # Remove the last " • "
                value = ''.join(cmd_names)[:-3] if len(cmd_names) > 1 else ''.join(cmd_names)
                embed.add_field(
                    name=f"📂 {category_name}",
                    value=value,
                    inline=False
                )
                
                # Check if we've reached the maximum number of fields (25)
                if len(embed.fields) >= 25:
                    embed.add_field(
                        name="And more...",
                        value="Too many commands to display. Use the slash command for better navigation.",
                        inline=False
                    )
                    break
        
        return embed
    
    def _create_help_text(self, ctx: commands.Context, categories: Dict[str, List[commands.Command]]) -> str:
        """Create a plain text version of the help message."""
        lines = [f"{self.bot.user.name} Help Menu\n"]
        
        for category, cmds in sorted(categories.items()):
            if not cmds:
                continue
                
            lines.append(f"\n📂 {category}:")
            cmd_chunk = []
            current_line = "  "
            
            for cmd in sorted(cmds, key=lambda x: x.name):
                if len(current_line) + len(cmd.name) + 4 > 2000:  # Leave room for other text
                    cmd_chunk.append(current_line.rstrip())
                    current_line = "  "
                current_line += f"`{cmd.name}` "
                
            if current_line.strip():
                cmd_chunk.append(current_line.rstrip())
                
            lines.extend(cmd_chunk)
            
        # Ensure the message doesn't exceed Discord's 2000 character limit
        message = "\n".join(lines)
        return message[:1997] + "..." if len(message) > 2000 else message
    
    async def _send_help_fallback(self, ctx: commands.Context, message: str, use_embed: bool):
        """Send a fallback help message when the main one fails."""
        if use_embed:
            embed = discord.Embed(
                title="❌ Help",
                description=message,
                color=Config.ERROR_COLOR
            )
            try:
                await ctx.send(embed=embed)
            except discord.HTTPException:
                await ctx.send(f"❌ {message}")
        else:
            await ctx.send(f"❌ {message}")
    
    @commands.hybrid_command(name="serverinfo", description="Display information about the server.")
    async def serverinfo(self, ctx: commands.Context):
        """Display information about the server."""
        guild = ctx.guild
        if not guild:
            return await ctx.send("❌ This command can only be used in a server.")
        
        # Get server features
        features = "\n".join(
            f"✅ {feature.replace('_', ' ').title()}" 
            for feature in sorted(guild.features)
        ) if guild.features else "No special features"
        
        # Create embed
        embed = discord.Embed(
            title=f"{guild.name} Server Info",
            color=Config.EMBED_COLOR,
            timestamp=discord.utils.utcnow()
        )
        
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)
        
        # Server information
        embed.add_field(name="🆔 Server ID", value=guild.id, inline=True)
        embed.add_field(name="👑 Owner", value=f"{guild.owner.mention}", inline=True)
        embed.add_field(name="📅 Created", value=f"<t:{int(guild.created_at.timestamp())}:R>", inline=True)
        
        # Member counts
        total_members = guild.member_count
        online_members = sum(1 for member in guild.members if member.status != discord.Status.offline)
        
        embed.add_field(
            name=f"👥 Members ({total_members})",
            value=(
                f"🟢 {online_members} online\n"
                f"🔴 {total_members - online_members} offline"
            ),
            inline=True
        )
        
        # Channel counts
        text_channels = len(guild.text_channels)
        voice_channels = len(guild.voice_channels)
        categories = len(guild.categories)
        
        embed.add_field(
            name="📚 Channels",
            value=(
                f"💬 {text_channels} text\n"
                f"🎙️ {voice_channels} voice\n"
                f"📁 {categories} categories"
            ),
            inline=True
        )
        
        # Other stats
        roles = len(guild.roles)
        emojis = len(guild.emojis)
        
        # Count members in voice channels
        in_voice = sum(len(vc.members) for vc in guild.voice_channels)
        
        embed.add_field(
            name="📊 Stats",
            value=(
                f"🎨 {emojis} emojis\n"
                f"🎭 {roles} roles\n"
                f"🔊 {in_voice} in voice"
            ),
            inline=True
        )
        
        # Server features
        embed.add_field(
            name="✨ Features",
            value=features if len(features) < 100 else "Too many to list!",
            inline=False
        )
        
        # Server boost status
        if guild.premium_subscription_count > 0:
            boost_level = guild.premium_tier
            boost_count = guild.premium_subscription_count
            
            if guild.premium_subscriber_role:
                boost_role = guild.premium_subscriber_role.mention
            else:
                boost_role = "No boost role"
            
            embed.add_field(
                name=f"🚀 Boosts (Level {boost_level})",
                value=(
                    f"Total Boosts: {boost_count}\n"
                    f"Boost Role: {boost_role}"
                ),
                inline=False
            )
        
        await ctx.send(embed=embed)
    
    @commands.hybrid_command(name="userinfo", description="Display information about a user.")
    @app_commands.describe(member="The member to get information about (defaults to you)")
    async def userinfo(self, ctx: commands.Context, member: Optional[discord.Member] = None):
        """Display information about a user."""
        member = member or ctx.author
        
        # Get user roles (excluding @everyone)
        roles = [role.mention for role in member.roles if role.name != "@everyone"]
        
        # Get user status
        status = str(member.status).title()
        if member.status == discord.Status.online:
            status = "🟢 Online"
        elif member.status == discord.Status.idle:
            status = "🌙 Idle"
        elif member.status == discord.Status.dnd:
            status = "⛔ Do Not Disturb"
        elif member.status == discord.Status.offline:
            status = "⚫ Offline"
        
        # Get user activity
        activity = None
        if member.activity:
            if member.activity.type == discord.ActivityType.playing:
                activity = f"🎮 Playing {member.activity.name}"
            elif member.activity.type == discord.ActivityType.streaming:
                activity = f"📺 Streaming {member.activity.name}"
            elif member.activity.type == discord.ActivityType.listening:
                activity = f"🎵 Listening to {member.activity.name}"
            elif member.activity.type == discord.ActivityType.watching:
                activity = f"👀 Watching {member.activity.name}"
            elif member.activity.type == discord.ActivityType.competing:
                activity = f"🏆 Competing in {member.activity.name}"
            else:
                activity = f"{member.activity.name}"
        
        # Create embed
        embed = discord.Embed(
            title=f"{member}",
            color=Config.EMBED_COLOR if member.color != discord.Color.default() else Config.EMBED_COLOR,
            timestamp=discord.utils.utcnow()
        )
        
        # Set thumbnail to user's avatar
        embed.set_thumbnail(url=member.display_avatar.url)
        
        # Basic info
        embed.add_field(name="🆔 User ID", value=member.id, inline=True)
        embed.add_field(name="📛 Nickname", value=member.display_name, inline=True)
        embed.add_field(name="🎭 Status", value=status, inline=True)
        
        # Account creation and join date
        embed.add_field(
            name="📅 Account Created",
            value=f"<t:{int(member.created_at.timestamp())}:R>",
            inline=True
        )
        
        if isinstance(member, discord.Member):
            embed.add_field(
                name="📥 Joined Server",
                value=f"<t:{int(member.joined_at.timestamp())}:R>" if member.joined_at else "Unknown",
                inline=True
            )
        
        # Activity
        if activity:
            embed.add_field(name="🎈 Activity", value=activity, inline=False)
        
        # Roles
        if roles:
            roles_text = " ".join(roles[-10:])  # Show only last 10 roles to avoid hitting embed limits
            if len(roles) > 10:
                roles_text += f"... and {len(roles) - 10} more"
            embed.add_field(name=f"🎨 Roles ({len(roles)})", value=roles_text, inline=False)
        
        # Footer with request info
        embed.set_footer(text=f"Requested by {ctx.author}", icon_url=ctx.author.display_avatar.url)
        
        await ctx.send(embed=embed)

    @commands.hybrid_command(name="avatar", description="Get a user's avatar.")
    @app_commands.describe(member="The member to get the avatar of (defaults to you)")
    async def avatar(self, ctx: commands.Context, member: Optional[discord.Member] = None):
        """Get a user's avatar."""
        member = member or ctx.author
        
        embed = discord.Embed(
            title=f"{member.name}'s Avatar",
            color=Config.EMBED_COLOR if member.color != discord.Color.default() else Config.EMBED_COLOR
        )
        
        # Get the highest quality avatar URL
        avatar_url = member.display_avatar.with_size(4096).url
        
        embed.set_image(url=avatar_url)
        
        await ctx.send(embed=embed)

async def setup(bot: commands.Bot) -> None:
    """Load the Utility cog."""
    await bot.add_cog(Utility(bot))

# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.
