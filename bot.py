import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="+", intents=intents)
TAX_PERCENT = 5

@bot.event
async def on_ready():
    print(f"✅ Bot Online: {bot.user} | Tax {TAX_PERCENT}%")

@bot.command(name="tax")
async def tax(ctx, amount: int = None):
    if amount is None:
        return await ctx.send("بنووسە: `+tax 100000`")
    tax_amount = int(amount * TAX_PERCENT / 100)
    total = amount + tax_amount
    embed = discord.Embed(title=f"💰 TAX - %{TAX_PERCENT}", color=0x2B2D31)
    embed.add_field(name="بڕی سەرەکی", value=f"{amount:,}", inline=True)
    embed.add_field(name="تاکس", value=f"{tax_amount:,}", inline=True)
    embed.add_field(name="کۆی گشتی", value=f"{total:,}", inline=False)
    await ctx.send(embed=embed)

@bot.command(name="nick")
@commands.has_permissions(manage_nicknames=True)
async def nick(ctx, member: discord.Member, *, new_name: str):
    try:
        await member.edit(nick=new_name)
        await ctx.send(f"✅ ناوی {member.mention} گۆڕدرا بۆ **{new_name}**")
    except:
        await ctx.send("❌ ناتوانم - ڕۆڵی من بەرز بکەرەوە.")

bot.run(TOKEN)
