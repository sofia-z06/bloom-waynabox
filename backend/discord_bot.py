import os
import discord
import re
import aiohttp
from discord.ext import commands
from dotenv import load_dotenv

# Import de tes services backend
from services.groq_services import GroqService
from services.conversation_service import ConversationService
from services.language_service import LanguageDetector

# 1️⃣ CONFIGURATION
load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
FASTFOREX_API_KEY = os.getenv("FASTFOREX_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

intents = discord.Intents.default()
intents.message_content = True 
bot = commands.Bot(command_prefix="!", intents=intents)

# Initialisation Bloom
groq_service = GroqService(api_key=GROQ_API_KEY)
conv_service = ConversationService()
lang_detector = LanguageDetector()

# 2️⃣ FONCTIONS APIS

async def get_weather(city: str) -> str:
    """Récupère la météo via OpenWeatherMap."""
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=fr"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            if response.status == 200:
                data = await response.json()
                temp = round(data["main"]["temp"])
                desc = data["weather"][0]["description"]
                return f"Il fait actuellement {temp}°C ({desc}) à {city}. Une météo idéale pour s'évader ! 🌞"
            return "Oups, je n'ai pas pu trouver la météo pour cette ville. 🗺️"

async def get_converted_price(amount: float, target_currency: str) -> str:
    """Convertit EUR vers devise cible via FastForex."""
    target_currency = re.sub(r'[^a-zA-Z]', '', target_currency).upper()[:3]

    if target_currency == "EUR" or not target_currency:
        return f"Le prix est de {amount}€. 😉"

    url = (
        f"https://api.fastforex.io/fetch-one"
        f"?from=EUR&to={target_currency}&api_key={FASTFOREX_API_KEY}"
    )

    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    rate = data["result"][target_currency]
                    converted_amount = round(amount * rate, 2)
                    return f"{amount}€ correspondent environ à **{converted_amount} {target_currency}**. 💸"
                else:
                    return f"Désolé, je ne connais pas la devise '{target_currency}'."
        except Exception as e:
            print(f"DEBUG: Erreur FastForex: {e}")
            return f"Le prix fixe est de {amount}€ ! 🌍"

# 3️⃣ LOGIQUE PRINCIPALE

@bot.event
async def on_ready():
    print(f'🌸 Bloom Bot est en ligne : {bot.user}')

@bot.event
async def on_message(message):
    # 1. Sécurité
    if message.author == bot.user:
        return

    # 2. PING OBLIGATOIRE (Le bot ne répond que si on l'appelle)
    if not (bot.user.mentioned_in(message) or "bloom" in message.content.lower()):
        if not message.content.startswith('!'):
            return

    # 3. NETTOYAGE DU MESSAGE
    raw_content = re.sub(r'<@!?[0-9]+>', '', message.content).strip()
    user_msg = raw_content.lower()
    clean_msg = user_msg.replace("?", "").replace("!", "").replace("¿", "").replace(",", "")

    # 4. DÉTECTION DE LANGUE via LanguageDetector (language_service.py)
    current_lang = lang_detector.detect(raw_content)

    # --- ACTION : MÉTÉO ---
    if any(k in user_msg for k in ["météo à", "temps à", "clima en"]):
        mots = clean_msg.split()
        try:
            trigger = "à" if "à" in mots else "en"
            index_city = mots.index(trigger) + 1
            city = mots[index_city].capitalize()
            async with message.channel.typing():
                res = await get_weather(city)
                await message.channel.send(res)
            return 
        except: pass

    # --- ACTION : DEVISE ---
    keywords_money = ["prix en", "convertir en", "combien en", "cuánto es", "en usd", "en gbp", "en chf"]
    if any(k in user_msg for k in keywords_money):
        mots = clean_msg.split()
        try:
            currency = "USD"
            for m in mots:
                if len(m) == 3 and m.isalpha() and m != "eur":
                    currency = m.upper()
            
            amount = 125.0
            for m in mots:
                if m.replace('.', '', 1).isdigit():
                    amount = float(m)
                    break
            
            async with message.channel.typing():
                res = await get_converted_price(amount, currency)
                await message.channel.send(res)
            return 
        except: pass

    # --- ACTION : IA (GROQ) ---
    async with message.channel.typing():
        try:
            user_id = str(message.author.id)

            conv = conv_service.get_or_create_conversation(
                user_id=user_id,
                conversation_id=user_id,
                language=current_lang
            )
            conv.language = current_lang
            
            conv.add_message("user", raw_content)
            
            history = [{"role": m.role, "content": m.content} for m in conv.messages]
            
            bot_response = await groq_service.generate_response(
                system_prompt=conv.get_system_prompt(),
                messages=history,
                temperature=0.7,
                max_tokens=200
            )
            
            conv.add_message("assistant", bot_response)
            conv_service.save_conversation(conv)

            await message.channel.send(bot_response)
        except Exception as e:
            print(f"Erreur Bloom: {e}")
            await message.channel.send("Oups, je bugue un peu. Réessaie ? 💙")

    await bot.process_commands(message)

# 4️⃣ RUN
if __name__ == "__main__":
    bot.run(DISCORD_TOKEN)