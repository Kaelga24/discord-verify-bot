#!/usr/bin/env python3
"""Simple Verify Bot - assigns Member role on button click."""

import discord
from discord.ext import commands
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_BOT_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID", "0"))
VERIFY_ROLE_NAME = os.getenv("VERIFY_ROLE", "Member")
WELCOME_CHANNEL = int(os.getenv("WELCOME_CHANNEL_ID", "0"))

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)


class VerifyView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="Verify",
        style=discord.ButtonStyle.success,
        emoji="\u2705",
        custom_id="verify_btn"
    )
    async def verify_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        try:
            guild = interaction.guild
            role = discord.utils.get(guild.roles, name=VERIFY_ROLE_NAME)

            # Auto-create the role if missing. A role the bot creates is placed
            # directly BELOW the bot's own top role, so the bot always has
            # hierarchy permission to assign it — no manual drag required.
            if not role:
                try:
                    role = await guild.create_role(
                        name=VERIFY_ROLE_NAME,
                        colour=discord.Colour(0x2ECC71),
                        mentionable=False,
                        reason="Auto-created by Verify Bot"
                    )
                    print(f"[VERIFY] Auto-created role '{VERIFY_ROLE_NAME}'")
                except discord.Forbidden:
                    await interaction.response.send_message(
                        f"Cannot create role '{VERIFY_ROLE_NAME}'. "
                        "Bot needs the **Manage Roles** permission.",
                        ephemeral=True
                    )
                    return

            if role in interaction.user.roles:
                await interaction.response.send_message(
                    "You are already verified!", ephemeral=True
                )
                return

            await interaction.user.add_roles(role, reason="Verified via button")
            await interaction.response.send_message(
                "Verified! You now have access to the server.", ephemeral=True
            )
            print(f"[VERIFY] {interaction.user} verified")
        except discord.Forbidden:
            await interaction.response.send_message(
                "Bot cannot assign role. Make sure the bot has **Manage Roles** "
                "and its role sits above the verify role.",
                ephemeral=True
            )
        except Exception as e:
            print(f"[ERROR] verify: {e}")
            if not interaction.response.is_done():
                await interaction.response.send_message(f"Error: {e}", ephemeral=True)


def get_verify_embed():
    embed = discord.Embed(
        title="Verify Your Account",
        description=(
            "Click the **Verify** button below to verify your account "
            "and gain access to the server.\n\n"
            "**Why verify?**\n"
            "- Protects against bots and spam\n"
            "- Unlocks all channels\n"
            "- Takes 1 second"
        ),
        color=0x2081E2
    )
    embed.set_footer(text="Click the button below")
    return embed


@bot.event
async def on_ready():
    print(f"[BOT] Logged in as {bot.user}")
    bot.add_view(VerifyView())

    # Sync commands
    try:
        if GUILD_ID:
            guild = discord.Object(id=GUILD_ID)
            bot.tree.copy_global_to(guild=guild)
            synced = await asyncio.wait_for(bot.tree.sync(guild=guild), timeout=30)
            print(f"[BOT] Synced {len(synced)} commands")
        else:
            synced = await bot.tree.sync()
            print(f"[BOT] Synced {len(synced)} commands globally")
    except Exception as e:
        print(f"[BOT] Sync error: {e}")

    # Auto-post verify panel
    if WELCOME_CHANNEL:
        try:
            ch = bot.get_channel(WELCOME_CHANNEL) or await bot.fetch_channel(WELCOME_CHANNEL)
            if ch:
                # Delete old verify panels
                async for msg in ch.history(limit=20):
                    if msg.author.id == bot.user.id and msg.embeds:
                        title = msg.embeds[0].title or ""
                        if "Verify" in title:
                            await msg.delete()
                            print(f"[BOT] Deleted old verify panel")

                # Post fresh panel
                msg = await ch.send(embed=get_verify_embed(), view=VerifyView())
                try:
                    await msg.pin(reason="Verify panel")
                    print(f"[BOT] Pinned verify panel in #{ch.name}")
                except:
                    print(f"[BOT] Posted verify panel (no pin permission)")
        except Exception as e:
            print(f"[BOT] Auto-post error: {e}")


@bot.command(name="verify_panel")
async def verify_panel(ctx):
    """Manual: post verify panel in current channel."""
    msg = await ctx.send(embed=get_verify_embed(), view=VerifyView())
    try:
        await msg.pin()
        await ctx.message.delete()
    except:
        pass


@bot.command(name="sync")
async def sync_cmd(ctx):
    """Force re-sync slash commands."""
    await ctx.send("Syncing...")
    try:
        if GUILD_ID:
            guild = discord.Object(id=GUILD_ID)
            bot.tree.copy_global_to(guild=guild)
            synced = await bot.tree.sync(guild=guild)
        else:
            synced = await bot.tree.sync()
        await ctx.send(f"Synced {len(synced)} commands")
    except Exception as e:
        await ctx.send(f"Error: {e}")


if __name__ == "__main__":
    if not TOKEN:
        print("ERROR: DISCORD_BOT_TOKEN not set in .env")
        exit(1)
    bot.run(TOKEN)
