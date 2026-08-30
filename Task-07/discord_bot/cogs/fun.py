import random
import discord
from discord.ext import commands
import aiohttp
base =  "https://api.api-onepiece.com/v2"

class fun(commands.Cog):
    def __init__(self,bot):
        self.bot = bot
    @commands.command(name="roast")
    async def roast(self, ctx, member: discord.Member):
        roasts = [
            "Your battle strategy belongs in a tutorial level.",
            "Even Buggy the Clown thinks your bounty is too low.",
            "You must have eaten the Flop-Flop Fruit because all you do is fail.",
            "Brook has more skin in the game than you do, and he's literally just bones."
            "Your sense of direction makes Zoro look like a GPS navigator.",
            "Your bounty is so low the World Government doesn't even bother printing your poster.",
            "Your Haki is so weak it wouldn't even knock out a sea knockoff."
            ]
        await ctx.send(f"{member.mention}, {random.choice(roasts)}")
    @commands.command(name="logpose")
    async def logpose(self,ctx):
        sec = random.choice(["charcter","devilfruit","location"])
        async with aiohttp.ClientSession() as session:
            try:
                if (sec == "charcter"):
                            charurl= f"{base}/characters/en"
                            async with session.get(charurl, timeout=10) as response:
                                 if(response.status == 200):
                                      charcter = await response.json()
                                      bountychar = []
                                      for c in charcter:
                                           if (c.get("bounty") != ""):
                                                bountychar.append(c)
                                      char = random.choice(bountychar)
                                      agetxt = char.get('age')
                                      age =""
                                      for x in agetxt:
                                            if x.isdigit():
                                                  age = age+x
                                      embed = discord.Embed(title = f"Bounty Poster: {char.get('name', 'Unkown Pirate')} ☠️",
                                                            description = f"Job is {char.get('job','Unknown')}",
                                                            color=discord.Color.red())
                                      embed.add_field(name = "Bounty 💰", value=f"**₿ {char.get('bounty' , 'Unknown')}**",inline=False)
                                      embed.add_field(name="Age 🎂 ", value=f" {age} years", inline=True)
                                      embed.add_field(name="Height 🧍‍♂️", value=f"**{char.get('size', 'Unknown')}**", inline=True)
                                      await ctx.send(embed=embed)
                                 else:
                                      await ctx.send(f"⚠️ API Error")
                elif (sec == "devilfruit"):
                            fruiturl= f"{base}/fruits/en"
                            async with session.get(fruiturl, timeout=10) as response:
                                    if(response.status == 200):
                                        fruit = await response.json()
                                        devil = random.choice(fruit)
                                        embed = discord.Embed(title = f"Devil Fruit 🍇 : {devil.get('roman_name', 'Unkown fruit')} ({devil.get('name', 'Unknown')})",
                                                            color=discord.Color.purple())
                                        embed.add_field(name = "**Description 🖊️**", value=f"{devil.get('description')}",inline=False)
                                        embed.add_field(name="**Devil Fruit Type 🍓**", value=f"{devil.get('type', 'Unknown')}", inline=True)
                                        imgurl= devil.get('filename')
                                        embed.set_image(url=imgurl)
                                        await ctx.send(embed=embed)
                                    else:
                                        await ctx.send(f"⚠️ API Error")
                elif (sec == "location"):
                            locurl= f"https://www.onepieceapi.com/api/islands"
                            async with session.get(locurl, timeout=10) as response:
                                    if(response.status == 200):
                                        location = await response.json()
                                        loc = random.choice(location)
                                        name = loc.get('name',{})
                                        embed = discord.Embed(title = f"Grandline Intel 🔍: {name.get('en','Unknown')} ",
                                                            color=discord.Color.green())
                                        embed.add_field(name = "Region 🏝️ ", value=f"located 📍 in {loc.get('sea','Unknown')}",inline=False)
                                        imgurl= loc.get('image_url')
                                        embed.set_image(url=imgurl)
                                        await ctx.send(embed=embed)
                                    else:
                                        await ctx.send(f"⚠️ API Error")
    
            except Exception as e:
                await ctx.send(f"Failed to connect to the Grand Line network")                                    
async def setup(bot):
    await bot.add_cog(fun(bot))