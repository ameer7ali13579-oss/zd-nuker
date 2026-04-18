import discord
from discord.ext import commands

TOKEN = 'MTQ5NDczNTI2OTgzNDc4NDg2OQ.GzHOSp.bonT7ZtpOUobqoV3-a6WHXHeXt5-S1pJxTlPiE' 

intents = discord.Intents.all()
bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'✅ {bot.user} شغال الآن وعاش القائد زيد!')
    try:
        synced = await bot.tree.sync()
        print(f"✅ تمت مزامنة الأوامر بنجاح")
    except Exception as e:
        print(f"❌ فشل المزامنة: {e}")

@bot.tree.command(name="nuke", description="تدمير الروم وإعادة بنائه فوراً")
@commands.has_permissions(manage_channels=True)
async def nuke(interaction: discord.Interaction):
    channel = interaction.channel
    position = channel.position
    new_channel = await channel.clone(reason="ZD Nuke")
    await channel.delete()
    await new_channel.edit(position=position)
    await new_channel.send("🌑 **تم الكسوف.. القائد زيد هنا!**")

bot.run(TOKEN)
