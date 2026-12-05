import discord
from discord import app_commands
from dotenv import load_dotenv
import os
import random
import asyncio

# Information to log in
load_dotenv()
login = os.getenv("token")
user = os.getenv("user_id")
guild = os.getenv("guild")

# Set intents for what the bot can hear
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)
my_guild = discord.Object(id=guild)

# Create function to say hello when user says hello

@client.event
async def on_message(message):
    if message.author == client.user or message.author.id != int(user):
        return
    
    if message.content.lower().startswith("hello"):
        await message.channel.send("Hello!")
        
# We will be creating simple commands such as /flip and /roll and /pick
# First lets create a function for /flip - will need to look up app_commands and CommandsTree

@tree.command(name = "flip", description = "Flip a coin", guild = my_guild)
async def flip(interaction: discord.Interaction):
    if interaction.user.id != int(user):
        return
    result = random.choice(["Heads", "Tails"])
    await interaction.response.send_message(f"The coin landed on {result}")
    
@tree.command(name = "roll", description = "Roll a D6", guild = my_guild)
async def roll(interaction: discord.Interaction):
    if interaction.user.id != int(user):
        return
    result = random.randint(1,6)
    await interaction.response.send_message(f"You have rolled a {result}")

@tree.command(name = "pick", description = "Give your choices and bot will pick randomly", guild = my_guild)
async def pick(interaction: discord.Interaction):
    if interaction.user.id != int(user):
        return
    await interaction.response.send_message("Enter up to **3 choices** one message at a time or type **quit** to end early: ")
    choices = []
    
    def check(message: discord.Message):
        return (message.author == interaction.user and message.channel == interaction.channel)
    
    for i in range(1,4):
        try:
            msg = await client.wait_for("message", check=check, timeout = 30.0)
        except asyncio.TimeoutError:
            await interaction.followup.send("Timed out waiting for a response. Command Cancelled")
            return
        
        user_txt = msg.content.strip()
        
        if user_txt.lower() == "quit":
            break
        
        choices.append(user_txt)
        
        if i < 3:
            await interaction.followup.send(f"Added **{user_txt}**. Enter **Choice {i +1}** or type **quit**: ")
            
    if not choices:
        await interaction.followup.send("You did not enter any choices")
        return
    
    top_pick = random.choice(choices)
    await interaction.followup.send(f"From **{', '.join(choices)}**, I pick **{top_pick}**")

# Run bot
@client.event
async def on_ready():
    await tree.sync(guild = my_guild)
    print(f"Bot is now online as {client.user}")
    
client.run(login)