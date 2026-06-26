import os
import json
import asyncio
import discord
from collections import defaultdict
from discord.ext import commands
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.environ["DISCORD_TOKEN"]
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")

groq_client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None
TEXT_MODEL = "llama-3.3-70b-versatile"

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

MAX_HISTORY = 10
HISTORY_FILE = "chat_history.json"
chat_histories = defaultdict(list)

# ====== FIXED SAVE / LOAD ======
def history_key_str(ctx):
    """Tuple ki jagah simple string key use karenge"""
    guild_id = ctx.guild.id if ctx.guild else 0
    return f"{guild_id}-{ctx.channel.id}-{ctx.author.id}"

def save_history():
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(dict(chat_histories), f, ensure_ascii=False, indent=4)
        print(f"✅ History saved to {os.path.abspath(HISTORY_FILE)}") # Pura path print karega
    except Exception as e:
        print(f"❌ History save failed: {e}")

def load_history():
    global chat_histories
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                chat_histories = defaultdict(list, data)
            print(f"📂 Loaded {len(chat_histories)} histories from file")
        except Exception as e:
            print(f"❌ History load failed: {e}")
# ======================================

def _call_groq(messages):
    return groq_client.chat.completions.create(
        model=TEXT_MODEL,
        messages=messages,
        max_tokens=500,
    )

@bot.event
async def on_ready():
    load_history()
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")
    print("Bot is ready! Using Groq (Llama 3.3) for AI commands.")

@bot.command(name="hello")
async def hello(ctx):
    await ctx.send("Assalamualaikum")

@bot.command(name="about")
async def about(ctx):
    embed = discord.Embed(
        title="About This Bot",
        description=(
            "I'm an AI-powered Discord bot built with **Replit Agent**\n\n"
            "**Commands:**\n"
            "`!hello` — Greeting\n"
            "`!ai <question>` — Ask me anything (remembers conversation)\n"
            "`!forget` — Clear your conversation history\n"
            "`!about` — Show this message"
        ),
        color=discord.Color.purple(),
    )
    embed.set_footer(text="Built with Replit Agent · Powered by Groq (Llama 3.3 70B)")
    await ctx.send(embed=embed)

@bot.command(name="ai")
async def ai(ctx, *, question: str = None):
    if not groq_client:
        await ctx.send("AI is currently unavailable. No Groq API key configured.")
        return
    if question is None:
        await ctx.send("Please provide a question. Usage: `!ai <your question>`")
        return

    key = history_key_str(ctx) # <-- String key use ho rahi ab
    history = chat_histories[key]
    print(f"Using key: {key}, History len: {len(history)}") # Debug print

    async with ctx.typing():
        try:
            history.append({"role": "user", "content": question})
            if len(history) > MAX_HISTORY * 2:
                chat_histories[key] = history[-(MAX_HISTORY * 2):]
                history = chat_histories[key]

            messages = [{"role": "system", "content": "You are a helpful assistant. Keep answers concise and under 1800 characters."}] + history
            response = await asyncio.to_thread(_call_groq, messages)
            answer = response.choices[0].message.content
            if len(answer) > 1900:
                answer = answer[:1900] + "..."

            history.append({"role": "assistant", "content": answer})
            save_history() # <-- Yahan save hoga
            await ctx.send(answer)
        except Exception as e:
            if history and history[-1]["role"] == "user":
                history.pop()
            await ctx.send(f"Sorry, something went wrong: {str(e)}")

@bot.command(name="forget")
async def forget(ctx):
    key = history_key_str(ctx)
    chat_histories[key] = []
    save_history()
    await ctx.send("Your conversation history has been cleared!")

bot.run(DISCORD_TOKEN)