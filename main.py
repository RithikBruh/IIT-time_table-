# pip install -U discord.py
#Create an application in discord and then a bot

import discord
import get_time_table
# from keep_alive import keep_alive
import os
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

# Access values
TOKEN = os.getenv("TOKEN")


days = [
    "Monday","Tuesday", "Wednesday", "Thursday", "Friday"]

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Logged in as {client.user}')


@client.event
async def on_message(message):
    if message.author != client.user:
            
        if message.content.lower() == 'hi':
            await message.channel.send('Hello from Python bot!')
        
        elif 'time table' in message.content.lower():
            time_table = get_time_table.get_time_table()
            await message.channel.send('Here is your time table for today :\n\n' + time_table)
            # TODO : add emojils for fun

        elif 'week' in message.content.lower():
            for day in days :
                time_table = get_time_table.get_time_table(day=day)
                divider = "-----------------------------"
                await message.channel.send(f'\n\n{divider} {day} :\n\n' + time_table)

        if "data" in message.content.lower() :
            pass #TODO : In future add functionality to get data I am using 

# keep_alive()

# 🔐 Securely get your bot token

client.run(TOKEN) 
# client.run(TOKEN)