from twitchio.ext import commands
import datetime
import os

# Configuration
CHANNELS = ["benjamool"]
TOKEN = os.getenv("TWITCH_ACCESS_TOKEN", "zwlt7u73fpzwy7wxmmcmkzg13touig")
NICK = "Saturus"

# Ensure TOKEN has oauth: prefix
if not TOKEN.startswith("oauth:"):
    TOKEN = f"oauth:{TOKEN}"

class Bot(commands.Bot):

    def __init__(self):
        super().__init__(token=TOKEN, prefix="!", initial_channels=CHANNELS)

    async def event_ready(self):
        print(f"🤖 Bot ist online!")
        print(f"Logged in as: {self.nick}")
        print(f"Monitoring channels: {', '.join(CHANNELS)}")

    async def event_message(self, message):
        # Ignoriere eigene Nachrichten
        if message.echo:
            return
        
        # Loggen
        with open("chatlogs.txt", "a", encoding="utf-8") as f:
            time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            line = f"[{time}] {message.channel.name} | {message.author.name}: {message.content}\n"
            f.write(line)
            print(line.strip())  # Also print to console
        
        # Bits erkennen
        if hasattr(message, 'tags') and message.tags and 'bits' in message.tags:
            bits = message.tags['bits']
            with open("bitslogs.txt", "a", encoding="utf-8") as f:
                time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                line = f"[{time}] {message.channel.name} | {message.author.name} hat {bits} Bits gespendet!\n"
                f.write(line)
                print(f"💎 {line.strip()}")

bot = Bot()
bot.run()
