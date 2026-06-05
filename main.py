import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import random

load_dotenv()
# Intents ayarları için Discord portalından "Message Content"i açmayı unutma
bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())


@bot.event
async def on_ready():
    await bot.change_presence(activity=discord.Game("!yardim"))
    print(f"{bot.user} aktif!")


@bot.event
async def on_member_join(member):
    ch = discord.utils.get(member.guild.text_channels, name="genel")
    if ch:
        await ch.send(f"👋 Hoş geldin {member.mention}!")


# --- Komutlar ---

@bot.command()
async def ping(ctx):
    await ctx.send(f"🏓 Pong! `{round(bot.latency * 1000)}ms`")


@bot.command()
async def yardim(ctx):
    e = discord.Embed(title="📖 Komutlar", color=0x5865f2)
    e.add_field(
        name="Genel",
        value="`!ping` `!sunucu` `!kullanici` `!zar`",
        inline=False,
    )
    e.add_field(
        name="Moderasyon",
        value="`!kick` `!ban` `!temizle`",
        inline=False,
    )
    await ctx.send(embed=e)


@bot.command()
async def sunucu(ctx):
    g = ctx.guild
    e = discord.Embed(title=g.name, color=0x5865f2)
    e.add_field(name="Üyeler", value=g.member_count)
    e.add_field(name="Kanallar", value=len(g.text_channels))
    e.add_field(name="Roller", value=len(g.roles))
    await ctx.send(embed=e)


@bot.command()
async def kullanici(ctx, member: discord.Member = None):
    member = member or ctx.author
    e = discord.Embed(title=str(member), color=0x5865f2)
    e.add_field(name="ID", value=member.id)
    e.add_field(name="Katilim", value=member.joined_at.strftime("%d.%m.%Y"))
    e.set_thumbnail(url=member.display_avatar.url)
    await ctx.send(embed=e)


@bot.command()
async def zar(ctx, yuz: int = 6):
    await ctx.send(f"🎲 {random.randint(1, yuz)}")


@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason="Sebep yok"):
    await member.kick(reason=reason)
    await ctx.send(f"👢 {member} atildi. Sebep: {reason}")


@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason="Sebep yok"):
    await member.ban(reason=reason)
    await ctx.send(f"🔨 {member} yasaklandi. Sebep: {reason}")


@bot.command()
@commands.has_permissions(manage_messages=True)
async def temizle(ctx, sayi: int = 5):
    await ctx.channel.purge(limit=sayi + 1)
    msg = await ctx.send(f"🗑️ {sayi} mesaj silindi.")
    await msg.delete(delay=3)


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ Yetkin yok.")
    elif isinstance(error, commands.MemberNotFound):
        await ctx.send("❌ Üye bulunamadi.")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("❌ Eksik argüman.")
    else:
        await ctx.send(f"⚠️ Hata: {error}")


# Token'ı .env dosyasından okuyoruz
bot.run(os.getenv("DISCORD_TOKEN"))
