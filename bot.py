import discord
from discord.ext import tasks
import datetime
import os

TOKEN = os.getenv("TOKEN")
CANAL_ID = 1467160933855002769

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print("Bot online!")
    mensagens.start()

@tasks.loop(minutes=1)
async def mensagens():
    agora = datetime.datetime.now().strftime("%H:%M")
    canal = client.get_channel(CANAL_ID)

    if canal is None:
        print("Canal não encontrado")
        return

    if agora == "08:00":
        await canal.send(
            "Bom dia Bruno ☀️",
            file=discord.File("foto.png")
        )

    elif agora == "14:00":
        await canal.send(
            "Boa tarde Bruno 🌤️",
            file=discord.File("foto.png")
        )

    elif agora == "22:00":
        await canal.send(
            "Boa noite Bruno 🌙",
            file=discord.File("foto.png")
        )

client.run(TOKEN)
