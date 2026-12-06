import discord, base64, random
from discord.ext import commands
from discord import app_commands

ruski = list("яшертыуиопасдфгчйклзхцвбнмЯШЕРТЫУИОПАСДФГЧЙКЛЗХЦВБНМ")
anglophone = list("qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM")

class Fun(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="base64-decode", description="decode base64")
    @app_commands.describe(string="text")
    @app_commands.user_install()
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def unb64(self, ctx: commands.Context, string: str):
        try:
            await ctx.response.send_message(f"decoded:\n`{base64.b64decode(string+'==').decode('utf-8')}`")
        except Exception as e:
            await ctx.channel.send(f"500 internal server error\n-# {e}")

    @app_commands.command(name="base64-encode", description="undecode base64")
    @app_commands.describe(string="text")
    @app_commands.user_install()
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def b64(self, ctx: commands.Context, string: str):
        try:
            byte = base64.b64encode(bytes(string, 'utf-8')) # bytes
            await ctx.response.send_message(f"encoded:\n`{byte.decode('utf-8')}`")
        except Exception as e:
            await ctx.channel.send(f"500 internal server error\n-# {e}")

    text = app_commands.Group(
        name="text",
        description="text commands"
    )

    @text.command(name="reverse", description="reverses text")
    @discord.app_commands.describe(text="text to reverse")
    @discord.app_commands.user_install()
    @discord.app_commands.allowed_installs(guilds=True, users=True)
    @discord.app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def reverse(self, ctx: commands.Context, text: str):
        await ctx.response.send_message(text[::-1])

    @text.command(name="randomcase", description="randomizes case of text")
    @discord.app_commands.describe(text="text to randomize case")
    @discord.app_commands.user_install()
    @discord.app_commands.allowed_installs(guilds=True, users=True)
    @discord.app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def randomcase(self, ctx: commands.Context, text: str):
        kreisifed = ''.join(x.upper() if random.randint(0,1) else x for x in text.lower())
        await ctx.response.send_message(kreisifed)

    @text.command(name="scramble", description="scrambles text")
    @discord.app_commands.describe(text="text to scramble", power="N to itterate (blank to fully scramble)")
    @discord.app_commands.user_install()
    @discord.app_commands.allowed_installs(guilds=True, users=True)
    @discord.app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def scrambletext(self, ctx: commands.Context, text: str, power: int = 0):
        if power < 0:
            return await ctx.response.send_message(f"__{ctx.user}__\na stupid idiot.\n\n...wait wrong bot")
        elif power > 2000:
            return await ctx.response.send_message(f'Here goes: "Pineapples grow on the moon and produce disco music." There, I said the stupidest thing ever!')
        elif power == 0:
            listed = list(text)
            random.shuffle(listed)
            res = "".join(listed)
            await ctx.response.send_message(res)
        else:
            listed = list(text)
            length = len(listed) - 1 # probably 1.1% faster and 3% more readable
            for n in range(power):
                ori = random.randint(0, length)
                dest = random.randint(0, length)
                listed[ori], listed[dest] = listed[dest], listed[ori]
            res = "".join(listed)
            await ctx.response.send_message(res)

    @text.command(name="uwu", description="catgirlifies text")
    @discord.app_commands.describe(text="text to uwu :3 nya mrrow")
    @discord.app_commands.user_install()
    @discord.app_commands.allowed_installs(guilds=True, users=True)
    @discord.app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def uwutext(self, ctx: commands.Context, text: str):
        res = text.lower()
        res = res.replace("r", "w")
        res = res.replace("l", "w")
        res = res.replace("v", "w")
        res += " :3"
        await ctx.response.send_message(res)

    @text.command(name="markthew_downne", description="adds random ass markdown to text")
    @discord.app_commands.describe(text="markthew down")
    @discord.app_commands.user_install()
    @discord.app_commands.allowed_installs(guilds=True, users=True)
    @discord.app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def uwutext(self, ctx: commands.Context, text: str):
        listed = text.split()
        res = []
        markdowns = ["__", "*", "**", "`", "~~", "||"]
        for word in listed:
            mdid = random.choice(markdowns)
            res.append(mdid+word+mdid)
        res = " ".join(res)
        await ctx.response.send_message(res)

    @text.command(name="spaces", description="makes text l i k e  t h i s")
    @discord.app_commands.describe(text="text to s p a c e")
    @discord.app_commands.user_install()
    @discord.app_commands.allowed_installs(guilds=True, users=True)
    @discord.app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def reverse(self, ctx: commands.Context, text: str):
        await ctx.response.send_message(" ".join(text))

    @text.command(name="factcheck", description="\"fact checks\" text")
    @discord.app_commands.describe(text="text to fax chec")
    @discord.app_commands.user_install()
    @discord.app_commands.allowed_installs(guilds=True, users=True)
    @discord.app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def reverse(self, ctx: commands.Context, text: str):
        h = 0
        out = []
        splittxt = text.split(" ")
        threshhold = random.randint(1, 9)

        for i, word in enumerate(splittxt):
            h+=1
            out.append(word)

            if h >= threshhold and i != len(splittxt) - 1:
                h = 0
                threshhold = random.randint(1, 9)
                out.append(random.choice(["❌", "<:picardia_woozy:1145359652691923085>", "⚠️", "❔", "📖", "✅"]))


        out.append(random.choice(["❌", "<:picardia_woozy:1145359652691923085>", "⚠️", "❔", "📖", "✅"]))
        await ctx.response.send_message(f"fact check:\n{' '.join(out)}")

    @text.command(name="casual", description="removes punctuation and capitalization")
    @discord.app_commands.describe(text="hello this sentence is crazy and has 17 periods in it isnt that crazy")
    @discord.app_commands.user_install()
    @discord.app_commands.allowed_installs(guilds=True, users=True)
    @discord.app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def castext(self, ctx: commands.Context, text: str):
        res = text.lower()
        res = res.replace(".", "")
        res = res.replace("?", "")
        res = res.replace("!", "")
        res = res.replace(",", "")
        res = res.replace("'", "")
        res = res.replace("\"", "")
        res = res.replace("*", "")
        res = res.replace("_", "")

        await ctx.response.send_message(res)

    @text.command(name="енглисчify", description="И ате санд")
    @discord.app_commands.describe(text="ок брунтер")
    @discord.app_commands.user_install()
    @discord.app_commands.allowed_installs(guilds=True, users=True)
    @discord.app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def ehhff(self, ctx: commands.Context, text: str):
        output = []
        for p in text:
            if p in anglophone:
                output.append(ruski[anglophone.index(p)])
            else:
                output.append(p)
        await ctx.response.send_message("".join(output))

    @text.command(name="deенглисчify", description="I ate sand")
    @discord.app_commands.describe(text="ok brunter")
    @discord.app_commands.user_install()
    @discord.app_commands.allowed_installs(guilds=True, users=True)
    @discord.app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def fewgweg(self, ctx: commands.Context, text: str):
        output = []
        for p in text:
            if p in ruski:
                output.append(anglophone[ruski.index(p)])
            else:
                output.append(p)
        await ctx.response.send_message("".join(output))

    @text.command(name="lowkey", description="lowkey this lowkey was lowkey stolen lowkey from lowkey abotmin lowkey")
    @discord.app_commands.describe(text="lowkey this lowkey is lowkey pointless lowkey", word="lowkey")
    @discord.app_commands.user_install()
    @discord.app_commands.allowed_installs(guilds=True, users=True)
    @discord.app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def lowkey(self, ctx: commands.Context, text: str, word: str = "lowkey"):
        await ctx.response.send_message(f"{word} "+f" {word} ".join(text.split())+f" {word}")

    @app_commands.command(name="dice", description="roles an amount of dices with sides")
    @app_commands.describe(sides="d1 to d1000", count="1 to 100 dice")
    @app_commands.user_install()
    @app_commands.allowed_installs(guilds=True, users=True)
    @app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
    async def dice(self, ctx: commands.Context, sides: int = 6, count: int = 1):
        if count < 1:
            await ctx.response.send_message(f"<:neocat_cry:1421380450445824120> you have **0** dice")
            return
        if count > 100:
            await ctx.response.send_message(f"<:normal:1173301276851843122> you try to roll the dice but **they scatter all over the place and you dont know what the hell you're doing**")
            return
        if (sides > 1000) or sides == 0:
            c = ""
            if count > 1:
                c = "c"
            await ctx.response.send_message(f"🎱 your spherical 'di{c}e' has rolled **away**")
            return
        if sides < 0:
            await ctx.response.send_message(f"get out")
            return

        if count == 1:
            if sides == 2:
                num = random.randint(1, 2)
                face = "Heads"
                if num == 2:
                    face = "Tails"
                await ctx.response.send_message(f"🪙 your coin has landed on **{face}** ({num})")
            else:
                await ctx.response.send_message(f"🎲 your d{sides} die has rolled a **{random.randint(1, sides)}**")
        else:
            diec = []
            for die in range(count):
                diec.append(random.randint(1, sides))
            await ctx.response.send_message(f"🎲 your d{sides} dice have rolled {diec} for a total of **{sum(diec)}**")

async def setup(bot):
    await bot.add_cog(Fun(bot))
