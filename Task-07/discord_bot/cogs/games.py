import random
import discord
from discord.ext import commands

class Games(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="duel")
    async def duel(self, ctx, obj: str):
        objs = ["stone", "paper", "scissors"]
        user_choice = obj.lower()

        if user_choice not in objs:
            return await ctx.send("Choice must be `stone`, `paper`, or `scissors`.")

        bot_choice = random.choice(objs)

        if user_choice == bot_choice:
            outcome = "It's a tie!"
        elif (
            (user_choice == "stone" and bot_choice == "scissors") or(user_choice == "paper" and bot_choice == "stone") or (user_choice == "scissors" and bot_choice == "paper")
        ):
            outcome = "🎉 You win!"
        else:
            outcome = "💥 Botmaster wins!"

        await ctx.send(f"**Duel:** You picked **{user_choice}**  Bot picked **{bot_choice}** **{outcome}**")

async def setup(bot):
    await bot.add_cog(Games(bot))