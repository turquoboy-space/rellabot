import discord
from discord.ext import commands
import asyncio
from datetime import datetime, timedelta, timezone
import os
import sys

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="re!", intents=intents)
token = os.getenv("TOKEN")

RESTRICTED_WORDS = ["stupid", "fuck", "shit", "ass", "damn", "ass", "dumbass", "motherfuck", "cunt", "nigg", "wigg", "negg", "nigg"]
ANTIBLUENOARMY_WORDS = ["vidliikiller", "babsent26", "kaizen", "doodle", "cyano", "rsc"]
LINK_WORDS = ["discord.gg"]


@bot.event
async def on_member_join(member: discord.Member):
    MIN_AGE = datetime.now(timezone.utc) - member.created_at
    if member.bot:
        return

    account_age = datetime.now(timezone.utc) - member.created_at
    if account_age >= MIN_AGE:
        return

    try:
        await member.send("To Prevent Raids, Your account is too new")
    except discord.Forbidden:
        pass

    await member.kick(reason="Account younger than 7 days")

@bot.event
async def on_message(message):
    # Prevent the bot from reacting to its own messages
    if message.author == bot.user:
        return


    content_lower = message.content.lower()

    hater_name = message.content.lower()
    if any(word in content_lower for word in RESTRICTED_WORDS):
        await message.channel.send(
            f"Follow rule 6, No cyberbullying, or invoking drama, thanks!",
        )
        return 
    if any(word in hater_name for word in ANTIBLUENOARMY_WORDS):
        await message.channel.send(
            f"Please do not talk about the Anti Blueno Army.\n\n\nFollow rule 7 and 9, No cyberbullying, or invoking drama, thanks!",
        )
        return 
        
    await bot.process_commands(message)

@bot.event
async def on_ready():
    print(f"An wild {bot.user} has been connected")
    await bot.change_presence(status=discord.Status.dnd, activity=discord.Game(name="Loading..."))
    await asyncio.sleep(3)
    await bot.change_presence(status=discord.Status.online)
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="you"))
   
    
    
@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason=None):
        await member.ban(reason=reason)
        await ctx.send(f"✅ **Successfully** Banned {member} for {reason}")
        try:
          await member.send(f"# 🔨 You have been banned from TurquoisemasterSpace\n\n# Reason: {reason}")
        except discord.Forbidden:
           pass

@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason=None):
        await member.kick(reason=reason)
        await ctx.send(f"✅ **Successfully** Kicked {member} for {reason}")
        try:
          await member.send(f"# 🥾 You have been kicked from TurquoisemasterSpace\n\n# Reason: {reason}")
        except discord.Forbidden:
           pass

@bot.command()
@commands.has_permissions(moderate_members=True)
async def message(ctx, member: discord.Member, *, message):
    await ctx.send(f"✅ **Successfully** Messaged {member}")
    await member.send(f"A Moderator has sent you a message: {message} on TurquoisemasterSpace\n-# The bot didn't do this action.")

@bot.command()
@commands.has_permissions(manage_messages=True)
async def p(ctx, amount: int):
    if amount < 1 or amount > 100:
        await ctx.send("❌ **Please** specify a number **between** 1 **and** 100.")
        return
    
    deleted = await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f"✅ **Successfully** purged {len(deleted) - 1} messages.")

@bot.command()
async def unban(ctx, member: discord.User):
    await ctx.send(f"✅ **Successfully** unbanned {member.display_name}")
    await member.unban(user)

    

    
async def handle_missing_perms(ctx, error, action):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send(f"Sorry, but you do **not** have permission to {action} members.")



    


            
bot.run(token)
