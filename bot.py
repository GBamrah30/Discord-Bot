from config import *
import discord
from discord import app_commands
from discord.app_commands import Choice
import random
import to_do_list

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

#Create a to do list
todo = app_commands.Group(name="todo", description="Manage your to-do list")


@todo.command(name="add", description="Add a task to your list")
@app_commands.describe(task="What do you need to do?")
async def todo_add(interaction: discord.Interaction, task: str):
    if interaction.user.id != int(user):
        return

    task = task.strip()
    if not task:
        await interaction.response.send_message("You can't add an empty task.")
        return

    new_id = to_do_list.add_task(task)             # THINK: save it, get its ID back
    await interaction.response.send_message(f"Added #{new_id}: {task}")


@todo.command(name="list", description="View your to-do list")
async def todo_list(interaction: discord.Interaction):
    if interaction.user.id != int(user):
        return

    rows = to_do_list.view_tasks()
    if not rows:
        await interaction.response.send_message("Your to-do list is empty.")
        return

    lines = []
    total = 0
    for task_id, task, status in rows:
        line = f"#{task_id} [{status}] {task}"
        if total + len(line) > 1900:
            lines.append("...list too long to show in full.")
            break
        lines.append(line)
        total += len(line) + 1

    await interaction.response.send_message("\n".join(lines))


@todo.command(name="done", description="Mark a task as done")
@app_commands.describe(task_id="The task's number from /todo list")
async def todo_done(interaction: discord.Interaction, task_id: int):
    if interaction.user.id != int(user):
        return

    result = to_do_list.complete_task(task_id)

    if result == "missing":
        await interaction.response.send_message(f"There's no task #{task_id}.")
        return
    if result == "already_done":
        await interaction.response.send_message(f"Task #{task_id} is already done.")
        return

    await interaction.response.send_message(f"Marked #{task_id} as done.")


@todo.command(name="remove", description="Delete a task from your list")
@app_commands.describe(task_id="The task's number from /todo list")
async def todo_remove(interaction: discord.Interaction, task_id: int):
    if interaction.user.id != int(user):
        return

    if not to_do_list.remove_task(task_id):        # False = nothing deleted = ID didn't exist
        await interaction.response.send_message(f"There's no task #{task_id}.")
        return

    await interaction.response.send_message(f"Removed task #{task_id}.")


tree.add_command(todo, guild=my_guild)


# Run bot
@client.event
async def on_ready():
    await tree.sync(guild = my_guild)
    print(f"Bot is now online as {client.user}")

to_do_list.create_table()
client.run(login)