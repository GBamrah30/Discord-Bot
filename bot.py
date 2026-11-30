import discord
from dotenv import load_dotenv
import os

# Retrieve information to login
load_dotenv()
login = os.getenv("token")
user = os.getenv("user_id")

# Set intents for bot
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# Create function to say hello when user says hello
@client.event
async def on_ready():
    print(f"Bot is now online as {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user or message.author.id != int(user):
        return
    
    if message.content.lower().startswith("hello"):
        await message.channel.send("Hello!")
        
# Run bot
client.run(login)