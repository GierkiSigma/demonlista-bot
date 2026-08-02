import os
import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

GUILD_ID = 1530075627590389830
MY_GUILD = discord.Object(id=GUILD_ID)
DEMON_LIST_FILE = os.getenv("DEMON_LIST_FILE", "demonlista.txt")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.tree.command(name="demonlista", description="Wyświetla aktualną listę demonów z MagmaGDPS", guild=MY_GUILD)
async def demonlista(interaction: discord.Interaction):
    if not os.path.exists(DEMON_LIST_FILE):
        await interaction.response.send_message(
            f"⚠️ Nie znaleziono pliku `{DEMON_LIST_FILE}` na serwerze.", 
            ephemeral=True
        )
        return

    try:
        with open(DEMON_LIST_FILE, "r", encoding="utf-8") as file:
            demony = [line.strip() for line in file.readlines() if line.strip()]

        if not demony:
            await interaction.response.send_message("📜 Demon lista jest obecnie pusta.")
            return

        wiadomosc = "🔥 **DEMON LISTA — MagmaGDPS** 🔥\n\n"
        for index, demon in enumerate(demony, start=1):
            wiadomosc += f"#{index} - {demon}\n"

        await interaction.response.send_message(wiadomosc)

    except Exception as e:
        print(f"❌ Błąd podczas odczytu pliku demon listy: {e}")
        await interaction.response.send_message("⚠️ Błąd podczas odczytywania demon listy.", ephemeral=True)


@bot.event
async def on_ready():
    print(f"✅ Zalogowano jako {bot.user.name}")
    try:
        # 1. Czyszczenie starych komend globalnych (zostaną usunięte z Discorda)
        bot.tree.clear_commands(guild=None)
        await bot.tree.sync(guild=None)
        print("🧹 Usunięto stare komendy globalne!")

        # 2. Rejestracja i synchronizacja wyłącznie nowej komendy serwerowej
        synced = await bot.tree.sync(guild=MY_GUILD)
        print(f"⚡ Zarejestrowano {len(synced)} komendę dla serwera!")
    except Exception as e:
        print(f"❌ Błąd synchronizacji: {e}")


bot.run(os.getenv("TOKEN"))