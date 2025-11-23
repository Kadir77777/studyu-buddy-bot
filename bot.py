
import os
import json
import random
import logging
from typing import Optional

import requests
import discord
from discord.ext import commands
from dotenv import load_dotenv

# --- Load environment ---
load_dotenv()
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
COMMAND_PREFIX = os.getenv("COMMAND_PREFIX", "!")

# --- Intents ---
intents = discord.Intents.default()
intents.message_content = True  # Required for prefix commands
intents.members = True          # For usercount command

# --- Logging setup ---
os.makedirs("logs", exist_ok=True)
os.makedirs("logs", exist_ok=True)  # ensure log folder exists
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("logs/bot.log", encoding="utf-8")
    ]
)
log = logging.getLogger("study-buddy-bot")

# --- Bot initialization ---
bot = commands.Bot(command_prefix=COMMAND_PREFIX, intents=intents)

# --- Helper: quote fetch with local fallback ---
def fetch_quote() -> Optional[dict]:
    """Fetch a random quote from the Quotable API.
    Returns a dict with keys 'content' and 'author'. If the API fails, tries local file.
    """
    try:
        r = requests.get("https://api.quotable.io/random", timeout=10)
        r.raise_for_status()
        data = r.json()
        content = data.get("content")
        author = data.get("author")
        if content:
            return {"content": content, "author": author or "Unknown"}
    except requests.exceptions.RequestException as e:
        log.error(f"QUOTE API error: {e}")
    # Fallback to local quotes file
    try:
        with open("data/quotes.json", "r", encoding="utf-8") as f:
            quotes = json.load(f)
        if quotes:
            q = random.choice(quotes)
            return {"content": q, "author": "Local"}
    except Exception as fe:
        log.error(f"Local quotes fallback failed: {fe}")
    return None

# --- Events ---
@bot.event
async def on_ready():
    log.info(f"Logged in as {bot.user} (ID: {bot.user.id})")
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.listening, name=f"{COMMAND_PREFIX}help"))

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"⚠️ Missing parameter: `{error.param.name}`. Try `{COMMAND_PREFIX}help {ctx.command.name}`.")
        return
    if isinstance(error, commands.BadArgument):
        await ctx.send("⚠️ Bad argument. Please check your input format.")
        return
    if isinstance(error, commands.CommandNotFound):
        await ctx.send(f"🤖 Unknown command. Try `{COMMAND_PREFIX}help`.")
        log.warning(f"Unknown command by {ctx.author}: {ctx.message.content}")
        return
    log.exception(f"Unhandled error in command {getattr(ctx, 'command', None)}: {error}")
    await ctx.send("❌ Something went wrong on my end. The team has been notified.")

@bot.before_invoke
async def log_before(ctx):
    """Logs every command invocation before it runs."""
    log.info(f"Invoking {ctx.command} by {ctx.author} in #{ctx.channel} (guild: {ctx.guild})")

@bot.event
async def on_command_completion(ctx):
    """Logs when a command successfully completes."""
    log.info(f"Completed {ctx.command} for {ctx.author} in #{ctx.channel}")

# --- Commands ---
@bot.command(name="ping", help="Health check. Replies with Pong and latency.")
async def ping(ctx):
    latency_ms = round(bot.latency * 1000)
    await ctx.send(f"🏓 Pong! Latency: `{latency_ms} ms`")

@bot.command(name="quote", help="Get a random inspirational quote (API, fallback to local file).")
async def quote(ctx):
    q = fetch_quote()
    if not q:
        await ctx.send("⚠️ I couldn't fetch a quote right now. Please try again later.")
        return
    await ctx.send(f"💬 {q['content']} — *{q['author']}*")

@bot.command(name="usercount", help="Shows member count in this server.")
@commands.guild_only()
async def usercount(ctx):
    guild = ctx.guild
    await ctx.send(f"👥 Members in **{guild.name}**: `{guild.member_count}`")

# --- Entry point ---
if __name__ == "__main__":
    if not DISCORD_TOKEN:
        raise RuntimeError("DISCORD_TOKEN is missing. Add it to your .env file.")
    bot.run(DISCORD_TOKEN)