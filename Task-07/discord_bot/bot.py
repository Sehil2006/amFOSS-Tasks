import os 
import discord
import asyncio
from discord.ext import commands
from dotenv import load_dotenv
import database as db
load_dotenv()
token = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!" , intents=intents)

async def extention():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py"):
            await bot.load_extension(f"cogs.{filename[:-3]}")

@bot.event
async def on_ready():
    db.init_db()
    print(f"bot is online {bot.user.name} id {bot.user.id}")

async def main():
    async with bot:
        await extention()
        await bot.start(token)


asyncio.run(main())