import time
import discord
import random
from discord.ext import commands
import database as db
class economy(commands.Cog):
    def __init__(self,bot):
        self.bot = bot


    @commands.command(name="bounty")
    async def bounty(self,ctx):
        user = db.get_user(ctx.author.id,ctx.author.name)
        balance = user[2]
        name = user[1]
        await ctx.send(f"**{name}**,your current bounty is **₿{balance}**")


    @commands.command(name="setsail")
    async def setsail(self,ctx):
        user = db.get_user(ctx.author.id,ctx.author.name)
        last_daily = user[3]
        current_time = int(time.time())
        cooldwn = 86400
        remain = cooldwn -(current_time - last_daily)
        hours, remainder = divmod(remain, 3600)
        minutes, seconds = divmod(remainder, 60)
        if last_daily == 0:
            reward = random.randint(150,300)
            db.update_balance(ctx.author.id,reward)
            db.update_times(ctx.author.id,"last_daily",current_time)
            return await ctx.send(f"You set sail ⛵ and 🪎 Looted **₿{reward}**!")
        if remain < cooldwn:
            return await ctx.send(f"you are tired now 🫩, you can set sail ⛵ after ***{hours} hours {minutes} minute and {seconds} seconds***, Take a rest bro ")
        
        reward = random.randint(150,300)
        db.update_balance(ctx.author.id,reward)
        db.update_times(ctx.author.id,"last_daily",current_time)
        await ctx.send(f"You set sail and Looted **{reward}**!")


    @commands.command(name="trade")
    async def trade(self,ctx,member :discord.Member , amount :int):
        if (member.id == ctx.author.id):
            return await ctx.send("You cannot trade berries with yourself!")
        if (amount <= 0):
            return await ctx.send("The amount should be Greater than 0")
        senduser = db.get_user(ctx.author.id , ctx.author.name)
        reciveuser = db.get_user(member.id , member.name)

        if (senduser[2]<amount):
            return await ctx.send("the Transfer is Invalid ,Sender have insuffient berries")

        db.update_balance(member.id,amount)
        db.update_balance(ctx.author.id,-amount)
        await ctx.send(f"**{ctx.author.name}** traded **₿{amount}** to **{member.name}**")


    @commands.command(name="worstgeneration")
    async def worstgeneration(self,ctx):
        top5 = db.topuser(5)
        if not top5:
            return await ctx.send("the users are not found in Database")
        embed = discord.Embed(title = "☠️ The Worst Generation (Top Richest 💰)", color = discord.Color.gold())
        for x, (username , balance) in enumerate (top5 , start = 1):
            embed.add_field(name=f"#{x} {username}", value=f"₿ {balance} 💰", inline = False)
        await ctx.send(embed = embed)
        
        
    @commands.command(name="raid")
    async def raid(self,ctx,target :discord.Member):
        if(target.id == ctx.author.id ):
            return await ctx.send("**you cannot raid yourself**")
        raiduser = db.get_user(ctx.author.id , ctx.author.name)
        targetuser =  db.get_user(target.id , target.name)
        cooldown  = 3600
        currentime = int(time.time())
        last_rob = raiduser[4]
        remain = cooldown - (currentime - last_rob)
        if (last_rob == 0):
            if(targetuser[2]<20):
                return await ctx.send("Target is too **poor**")
            db.update_times(ctx.author.id , "last_rob",currentime)
            if (random.choice([True , False])):
                stolen = random.randint(10,min(100,targetuser[2]))
                db.update_balance(ctx.author.id, stolen)
                db.update_balance(target.id, -stolen)
                db.update_times(ctx.author.id , "last_rob",currentime)
                return await ctx.send(f"**Successful Raid!** {ctx.author.name} stole **₿{stolen}** from **{target.name}**")
            else:
                lose = random.randint(10, 50)
                db.update_balance(ctx.author.id, -lose)
                db.update_balance(target.id, lose)
                db.update_times(ctx.author.id , "last_rob",currentime)
                return await ctx.send(f"**Raid Failed!** **{ctx.author.name}** were caught and paid a fine of **₿{lose} **! to **{target.name}**3")
                

        if (remain<cooldown):
            minutes,seconds= divmod(remain , 60)
            return await ctx.send(f"Raid on cooldown! Wait **{minutes}minutes {seconds}seconds**.")
        if(targetuser[2]<20):
            return await ctx.send("Target is too **poor**")
        db.update_times(ctx.author.id , "last_rob",currentime)

        if (random.choice([True , False])):
            stolen = random.randint(10,min(100,targetuser[2]))
            db.update_balance(ctx.author.id, stolen)
            db.update_balance(target.id, -stolen)
            await ctx.send(f"**Successful Raid!** {ctx.author.name} stole **₿{stolen}** from **{target.name}**")
            db.update_times(ctx.author.id , "last_rob",currentime)
        else:
            lose = random.randint(10, 50)
            db.update_balance(ctx.author.id, -lose)
            db.update_balance(target.id, lose)
            await ctx.send(f"**Raid Failed!** **{ctx.author.name}** were caught and paid a fine of **₿{lose} **! to **{target.name}**")
            db.update_times(ctx.author.id , "last_rob",currentime)

async def setup(bot):
    await bot.add_cog(economy(bot))