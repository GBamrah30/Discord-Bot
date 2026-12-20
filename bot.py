import discord
from discord import app_commands
from discord.app_commands import Choice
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

@tree.command(name = "roll", description = "Roll a dice", guild = my_guild)
@app_commands.describe(dice = "Select a dice to roll.")
@app_commands.choices(dice=[
    Choice(name="D4", value = 4),
    Choice(name="D6", value = 6),
    Choice(name="D10", value = 10),
    Choice(name="D12", value = 12),
    Choice(name="D20", value = 20),
    
])
async def roll(interaction: discord.Interaction, dice: Choice[int]):
    if interaction.user.id != int(user):
        return
    
    result = random.randint(1, dice.value)
    await interaction.response.send_message(f"You have selected {dice.name} and have rolled {result}.")

@tree.command(name ="pick", description = "Bot picks randomly from user choices", guild = my_guild)
@app_commands.describe(choices = "Enter your choices with ',' in between e.g. choices: a, b, c")
async def pick(interaction: discord.Interaction, choices: str):
    if interaction.user.id != int(user):
        return
    #The below version is flexible, make it clean and add in ways to to prevent errors
    choices_raw = choices.split(",")
    choices_clean = []
    for c in choices_raw:
        c = c.strip()
        if c:
            choices_clean.append(c)
    
    if len(choices_clean) == 0:
        await interaction.response.send_message(f"You have not entered any choices.")
        return
        
    top_pick = random.choice(choices_clean)
    await interaction.response.send_message(f"I have picked {top_pick}.")

# Run bot
@client.event
async def on_ready():
    await tree.sync(guild = my_guild)
    print(f"Bot is now online as {client.user}")
    
client.run(login)