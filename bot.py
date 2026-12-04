import os, random, discord
from discord import app_commands

client = discord.Client(intents=discord.Intents.default())
tree = app_commands.CommandTree(client)


@tree.command(name="ping", description="Comprueba que el bot vive")
async def ping(i: discord.Interaction):
    await i.response.send_message(f"🏓 Pong! {round(client.latency * 1000)} ms")


@tree.command(name="dado", description="Tira un dado")
@app_commands.describe(caras="Número de caras (por defecto 6)")
async def dado(i: discord.Interaction, caras: app_commands.Range[int, 2, 1000] = 6):
    await i.response.send_message(f"🎲 Ha salido **{random.randint(1, caras)}** (d{caras})")


@tree.command(name="moneda", description="Cara o cruz")
async def moneda(i: discord.Interaction):
    await i.response.send_message(f"🪙 {random.choice(['Cara', 'Cruz'])}")


@tree.command(name="8ball", description="La bola mágica responde")
@app_commands.describe(pregunta="Tu pregunta de sí o no")
async def bola(i: discord.Interaction, pregunta: str):
    r = random.choice(["Sí, seguro 🔥", "Ni de broma 💀", "Pinta bien 👀",
                       "Pregunta luego", "Fahhh, claro que sí", "Yo no lo haría"])
    await i.response.send_message(f"🎱 **{pregunta}**\n{r}")


@tree.command(name="chiste", description="Un chiste")
async def chiste(i: discord.Interaction):
    chistes = [
        "¿Qué hace una abeja en el gimnasio? ¡Zum-ba! 🐝",
        "¿Por qué los pájaros vuelan al sur? Porque caminando tardarían mucho 🐦",
        "¿Qué le dice un 0 a un 8? Bonito cinturón 😎",
        "Mi PC y yo tenemos algo en común: los dos nos colgamos en lo mejor 💀",
    ]
    await i.response.send_message(random.choice(chistes))


@tree.command(name="roast", description="Un roast amistoso a alguien")
@app_commands.describe(usuario="A quién")
async def roast(i: discord.Interaction, usuario: discord.Member):
    frases = [
        "juega tan lento que el lag le pide que acelere 💀",
        "tiene más derrotas que Pokémon en un Pokéball roto",
        "es tan pro que hasta los bots le ganan 😂",
        "siempre llega al lobby justo cuando acaba la partida",
    ]
    await i.response.send_message(f"{usuario.mention} {random.choice(frases)}")


@tree.command(name="elegir", description="Elige entre opciones separadas por comas")
@app_commands.describe(opciones="Ejemplo: pizza, hamburguesa, sushi")
async def elegir(i: discord.Interaction, opciones: str):
    lista = [o.strip() for o in opciones.split(",") if o.strip()]
    if len(lista) < 2:
        await i.response.send_message("Dame al menos 2 opciones separadas por comas.")
        return
    await i.response.send_message(f"🤔 Yo elijo: **{random.choice(lista)}**")


@tree.command(name="ppt", description="Piedra, papel o tijera")
@app_commands.choices(jugada=[
    app_commands.Choice(name="Piedra 🪨", value="piedra"),
    app_commands.Choice(name="Papel 📄", value="papel"),
    app_commands.Choice(name="Tijera ✂️", value="tijera"),
])
async def ppt(i: discord.Interaction, jugada: app_commands.Choice[str]):
    bot = random.choice(["piedra", "papel", "tijera"])
    gana = {"piedra": "tijera", "papel": "piedra", "tijera": "papel"}
    if jugada.value == bot:
        res = "Empate 🤝"
    elif gana[jugada.value] == bot:
        res = "¡Ganas tú! 🔥"
    else:
        res = "¡Gano yo! 😎"
    await i.response.send_message(f"Tú: **{jugada.value}** | Yo: **{bot}**\n{res}")


@client.event
async def on_ready():
    await tree.sync()
    print(f"Conectado como {client.user}")


client.run(os.environ["DISCORD_TOKEN"])
