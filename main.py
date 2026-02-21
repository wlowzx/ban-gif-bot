import discord
import os

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

client = discord.Client(intents=intents)

GIF_LINK = "https://images-ext-1.discordapp.net/external/fl0gUcZ4qWI5vpXNYs07k9mMcpT74DSad7fnTW2gD6E/https/media3.giphy.com/media/v1.Y2lkPTczYjhmN2IxY241azZiZWZtZThub2UzbDc2cno0OXVnOTU1czhmeDhiMXo5azZwYiZlcD12MV9naWZzX2dpZklkJmN0PWc/KA3od9qKkvUQ0/giphy.mp4"

@client.event
async def on_ready():
    print(f"{client.user} aktif!")

@client.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content.startswith("!report"):
        parts = message.content.split()

        if len(parts) < 2:
            await message.channel.send("Kullanıcı ID girmen lazım.")
            return

        user_id = parts[1]

        try:
            user = await client.fetch_user(int(user_id))
            await message.guild.ban(user, reason="Report komutu ile banlandı")

            await message.channel.send(
                f"✅ {user} başarıyla banlandı!\n{GIF_LINK}"
            )

        except Exception as e:
            await message.channel.send("❌ Ban atılamadı.")
            print(e)

TOKEN = os.getenv("TOKEN")
client.run(TOKEN)