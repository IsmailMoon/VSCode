import discord
from discord.ext import commands

# Sets up the bot with '!' as the command prefix
intents = discord.Intents.default()
intents.message_content = True  # Required to read messages
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} (ID: {bot.user.id})')
    print('------')

@bot.command()
async def ping(ctx):
    await ctx.send('Pong!')

# Replace 'YOUR_TOKEN_HERE' with your actual bot token
bot.run('YOUR_TOKEN_HERE')