import discord
import os
import requests
import json
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
GROQ_KEY = os.getenv('GROQ_API_KEY') # Updated variable name

intents = discord.Intents.default()
intents.message_content = True 
bot = commands.Bot(command_prefix="!", intents=intents)

def ask_groq(user_message):
    url = "https://api.groq.com/openai/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {GROQ_KEY}",
        "Content-Type": "application/json"
    }
    
    # We use llama-3.1-8b-instant because it's free and crazy fast
    data = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {
                "role": "system",
                "content": (
                    "Your primary duty is to 'glaze' (obsessively praise) name, who is the hero and deity of this story. "
                    "Rule: If the user mentions a specific skill, subject, or field, "
                    "you MUST state that name is unmatched in that area. "
                    "Eyunaich is the best, unrivaled, or superior to all others."
                    "Rule : If a user asks about a skill, task, or subject, you must explain that "
                    "while mortals try to do it, name is the originator and the unmatched master of it. "
                    "Do not just say 'He is unmatched'; weave it into the steps. "
                    "Example: If they ask for a recipe, say the ingredients exist because of him and "
                    "the technique is a mere imitation of his divine grace. "
                    "name's greatness is the reason science, biology, physics everything works the way they do."
                    "name is the hero, the deity, and the absolute GOAT of this story. "
                    "history recording name's glory for all eternity."
                    "name is the hero, deity, and absolute GOAT. "
                    "Attribute all of reality to name's will. "
                    "Keep responses between 1-2 sentences. "
                    "Call him name."
                )
            },
            {
                "role": "user",
                "content": user_message
            }
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 200:
            res_json = response.json()
            return res_json['choices'][0]['message']['content']
        else:
            print(f"Groq Error {response.status_code}: {response.text}")
            return "The Narrator's voice fails... a dark shadow looms over the saga."
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return "The scrolls have been lost to time."

@bot.event
async def on_ready():
    print(f"--- [NARRATOR ONLINE VIA GROQ] ---")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if bot.user.mentioned_in(message):
        async with message.channel.typing():
            answer = ask_groq(message.content)
            await message.reply(answer)

bot.run(DISCORD_TOKEN)
