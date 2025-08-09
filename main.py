# pip install -r -u requirements.txt
# make sure to install the requirements.txt file
# Create an application in discord and then a bot

import json
import discord
import get_time_table
import os
from dotenv import load_dotenv
from datetime import datetime

# from keep_alive import keep_alive # for web server


def get_day(time_data):
    """Get the day of the week from a date string in dd-mm-yyyy format."""
    date_obj = datetime.strptime(time_data, "%d-%m-%Y")
    return date_obj.strftime("%A")


days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"Logged in as {client.user}")


@client.event
async def on_message(message):
    if message.author != client.user:

        if message.content.lower() == "hi":
            await message.channel.send("Hello from Python bot!")

        elif "time table" == message.content.lower():
            time_table = get_time_table.get_time_table()
            await message.channel.send(
                "Here is your time table for today :\n\n" + time_table
            )

        elif "time table" in message.content.lower():
            # FORMAT : time table dd-mm-yyyy
            time_data = message.content[11:]  # dd-mm-yyyy
            day = get_day(time_data)
            time_table = get_time_table.get_time_table(day=day, time_data=time_data)
            await message.channel.send(f"Time table on {time_data} :\n\n" + time_table)

        elif "week" == message.content.lower():
            for day in days:
                time_table = get_time_table.get_time_table(day=day)
                divider = "-----------------------------"
                await message.channel.send(f"\n\n{divider} {day} :\n\n" + time_table)

        if "data" in message.content.lower():
            pass  # TODO : In future add functionality to get data I am using

        if "course view" in message.content.lower():
            get_time_table.get_time_table()  # using this func so that courses_i_took is updated
            courses = get_time_table.courses_i_took

            if not courses:
                await message.channel.send("No courses found.")
            else:
                for code, course in courses.items():
                    await message.channel.send(f"Course: {course}\nCode: {code}")

        if "course delete" in message.content.lower():
            if "all" in message.content.lower():
                with open("courses.json", "w") as file:
                    json.dump({"course_codes": []}, file)  # Clear all courses
                    get_time_table.course_codes = []
                await message.channel.send(
                    "All courses have been deleted from the list."
                )

            else:
                course_codes_delete = message.content[14:].split(" ")
                with open("courses.json", "r") as file:
                    course_codes = json.load(file)["course_codes"]

                # Remove specified courses
                course_codes = [
                    code for code in course_codes if code not in course_codes_delete
                ]

                with open("courses.json", "w") as file:
                    json.dump({"course_codes": course_codes}, file)

                get_time_table.course_codes = course_codes

                await message.channel.send(
                    f"Courses deleted: {', '.join(course_codes_delete)}"
                )

        if "course add" in message.content.lower():
            course_codes_add = message.content[11:].split(" ")
            with open("courses.json", "r") as file:
                course_codes = json.load(file)["course_codes"]
            with open("courses.json", "w") as file:
                json.dump({"course_codes": course_codes + course_codes_add}, file)

            get_time_table.course_codes = course_codes + course_codes_add

            await message.channel.send(f"Courses added: {', '.join(course_codes_add)}")

        if "help" in message.content.lower():
            help_text = (
                "Available commands:\n"
                "- 'hi': Greet the bot\n"
                "- 'time table': Get today's time table\n"
                "- 'time table dd-mm-yyyy': Get time table for a specific date\n"
                "- 'week': Get time tables for the entire week (of the segment you are in)\n"
                "- 'course view': View all courses\n"
                "- 'course add <course_code>': Add courses to the list\n"
                "- 'course delete <course_code>': Delete specific courses from the list\n"
                "- 'course delete all': Delete all courses from the list\n"
            )
            await message.channel.send(help_text)


# keep_alive() #web server


# 🔐 Securely get your bot token
# Load the .env file
load_dotenv()

# Access values
TOKEN = os.getenv("TOKEN")

client.run(TOKEN)
