import discord
from discord.ext import commands
import random 
import os
import requests
tips = ["you cant type 'quit' to quit", "eating uranium is an extremely good idea!", "C is superior to C++", "Imagine using windows, cant be me", "Git Gud", "The cake is a lie", 'print("im pretty sure im writing this wrong")', "Im genunely convinced that Artemis 13 is peak", "Domain Expansion: Infinite Random bs", 'helloworld("print") \n \n Syntax Error: Never code again']
intents = discord.Intents.default()
intents.message_content = True
secret = "PUTTHEKEYHERE"
bot = commands.Bot(command_prefix='!', intents=intents)
recycleinstruction = (
    "**♻️ Come fare la raccolta differenziata correttamente**\n"
    "Per riciclare in modo efficace, svuota, sciacqua e separa i rifiuti per materiale seguendo le regole del tuo Comune.\n\n"
    "**Passaggi base:**\n"
    "• **Controlla le regole locali:** I colori dei bidoni e i giorni di ritiro cambiano da Comune a Comune (consulta l'app *Junker* o il calendario comunale).\n"
    "• **Svuota e riduci il volume:** Rimuovi i residui di cibo o liquidi per non contaminare gli altri materiali e schiaccia bottiglie e scatole.\n"
    "• **Niente sacchi neri:** Usa sacchetti trasparenti o compostabili (per l'umido) e getta la carta sfusa nei contenitori.\n"
    "• **Separa i materiali diversi:** Dividi le componenti quando possibile (es. tappo in plastica dal vasetto in vetro).\n\n"
    "**Materiali principali e isole ecologiche:**\n"
    "• **Carta e cartone:** Giornali, riviste, quaderni e scatole pulite. *(Attenzione: la carta sporca di cibo o unta, come il cartone della pizza macchiato d'olio, va nell'umido o nell'indifferenziato)*.\n"
    "• **Vetro:** Bottiglie e vasetti vuoti. *(Esclusi: cristallo, pirofile in Pyrex, specchi e lampadine)*.\n"
    "• **Plastica e metalli:** Bottiglie, flaconi, vaschette, lattine e scatolette. *(Esclusi: giocattoli o oggetti in plastica dura non da imballaggio)*.\n"
    "• **RAEE, pile e rifiuti speciali:** Pile scariche, farmaci scaduti, olio esausto, lampadine ed elettronica non vanno nei bidoni di casa, ma negli appositi contenitori stradali o all'isola ecologica."
)
reduceinstruction = (
    "**🌱 Come ridurre i rifiuti alla fonte**\n"
    "Ridurre significa evitare di produrre rifiuti fin dall'inizio ed è il passo più efficace per aiutare l'ambiente.\n\n"
    "**Acquisti e imballaggi:**\n"
    "• **Compra solo ciò che serve:** Fai una lista prima di uscire ed evita gli acquisti impulsivi che diventano subito oggetti inutili.\n"
    "• **Scegli pochi imballaggi:** Preferisci prodotti sfusi, alla spina o ricariche concentrate rispetto agli articoli monoporzione.\n"
    "• **Evita l'usa e getta:** Porta sempre con te borse riutilizzabili, borracce, tazze termiche e contenitori per il cibo.\n"
    "• **Scegli prodotti durevoli:** Preferisci articoli robusti, di qualità e riparabili rispetto a quelli economici e usa e getta.\n\n"
    "**Casa, cibo e carta:**\n"
    "• **Pianifica i pasti:** Controlla frigo e dispensa prima della spesa per non comprare doppioni e non sprecare cibo.\n"
    "• **Usa la stoffa al posto della carta:** Sostituisci scottex e tovaglioli usa e getta con strofinacci e tovaglioli lavabili.\n"
    "• **Passa al digitale:** Attiva bollette, estratti conto e abbonamenti online per eliminare la carta superflua.\n"
    "• **Prendi in prestito o noleggia:** Evita di comprare attrezzi, libri o abiti che userai una sola volta."
)
reuseinstruction = (
    "**🔄 Come riutilizzare gli oggetti in modo creativo**\n"
    "Riutilizzare significa dare una seconda vita a oggetti e materiali prima di buttarli, risparmiando risorse e denaro.\n\n"
    "**Casa e cucina:**\n"
    "• **Barattoli e contenitori:** Usa vasetti di vetro e vaschette del gelato per conservare spezie, legumi, avanzi o piccoli oggetti.\n"
    "• **Vecchi tessuti:** Trasforma magliette rovinate, lenzuola o asciugamani vecchi in stracci per le pulizie.\n"
    "• **Buste e scatole:** Conserva sacchetti della spesa, carta da regalo e scatole di cartone per riutilizzarli per future spedizioni o regali.\n"
    "• **Acqua di cottura:** Usa l'acqua di bollitura di pasta o verdure (raffreddata e senza sale) per innaffiare le piante.\n\n"
    "**Riparazione, scambio e donazione:**\n"
    "• **Ripara invece di buttare:** Aggiusta vestiti scuciti, piccoli elettrodomestici o mobili prima di sostituirli.\n"
    "• **Dona ciò che non usi:** Regala abiti in buono stato, libri, giocattoli e mobili a enti benefici, mercatini o amici.\n"
    "• **Compra e vendi usato:** Scegli piattaforme dell'usato o mercatini locali per dare nuova vita a oggetti ancora funzionanti.\n"
    "• **Upcycling creativo:** Trasforma cassette di legno, pallet o bottiglie in decorazioni, fioriere o organizer fai-da-te."
)

practices = (
    "**🌱 Buone pratiche per una raccolta differenziata perfetta**\n"
    "Ecco le regole d'oro e gli errori più comuni da evitare per non vanificare il riciclo:\n\n"
    "**✅ Cosa fare:**\n"
    "• **Schiaccia per lungo:** Appiattisci le bottiglie di plastica per il lungo (non dall'alto verso il basso), così occupano meno spazio e i macchinari le riconoscono meglio.\n"
    "• **Leggi l'etichetta ambientale:** Controlla sempre le sigle sul packaging (es. *PAP 20* per il cartone, *PET 1* per la plastica) per non sbagliare bidone.\n"
    "• **Usa solo sacchetti compostabili per l'umido:** Assicurati che riportino la dicitura *EN 13432* (mai buste di plastica tradizionale).\n"
    "• **Riusa prima di buttare:** Dai una seconda vita a barattoli in vetro, scatole e buste prima di avviarli al riciclo.\n\n"
    "**❌ Cosa NON fare:**\n"
    "• **Non lavare con acqua calda e sapone:** Basta svuotare bene i contenitori o dargli una sciacquata veloce a freddo per evitare sprechi d'acqua.\n"
    "• **Non buttare gli scontrini nella carta:** Sono stampati su carta termica che reagisce male al riciclo; vanno nell'indifferenziato.\n"
    "• **Non inserire oggetti nella plastica:** La raccolta della plastica riguarda solo gli *imballaggi* (bacinelle, giocattoli o posate non usa-e-getta vanno nell'indifferenziato o all'isola ecologica).\n"
    "• **Non abbandonare i rifiuti fuori dai cassonetti:** Anche se il bidone è pieno, lascia i sacchetti in un altro punto di raccolta o portali all'ecocentro."
)

quiz_rifiuti = [
    {
        "domanda": "Dove va gettato il cartone della pizza macchiato d'olio o sporco di cibo?",
        "risposta": "Nell'umido o nell'indifferenziato"
    },
    {
        "domanda": "Quali oggetti in vetro sono esclusi dalla raccolta del vetro?",
        "risposta": "Cristallo, pirofile in Pyrex, specchi e lampadine"
    },
    {
        "domanda": "Quale sigla devono riportare i sacchetti compostabili per l'umido?",
        "risposta": "EN 13432"
    },
    {
        "domanda": "In che modo vanno schiacciate le bottiglie di plastica per facilitare il riconoscimento dei macchinari?",
        "risposta": "Per il lungo (e non dall'alto verso il basso)"
    },
    {
        "domanda": "Dove vanno buttati gli scontrini fiscali?",
        "risposta": "Nell'indifferenziato (perché sono stampati su carta termica)"
    },
    {
        "domanda": "Quale app è consigliata per controllare i colori dei bidoni e i giorni di ritiro del proprio Comune?",
        "risposta": "Junker"
    },
    {
        "domanda": "Qual è il passo più efficace per aiutare l'ambiente prima ancora di riciclare o riutilizzare?",
        "risposta": "Ridurre i rifiuti alla fonte"
    },
    {
        "domanda": "Come si può riutilizzare l'acqua di cottura di pasta o verdure?",
        "risposta": "Per innaffiare le piante (una volta raffreddata e senza sale)"
    },
    {
        "domanda": "Perché nella raccolta della plastica non vanno inseriti giocattoli o bacinelle?",
        "risposta": "Perché la raccolta della plastica riguarda solo gli imballaggi"
    },
    {
        "domanda": "Dove vanno conferiti pile scariche, farmaci scaduti, olio esausto e RAEE?",
        "risposta": "Negli appositi contenitori stradali o all'isola ecologica"
    }
]

totalpoints = 90
usertips = ['esempio: La sezione biologica di Carrefour vende prodotti riciclabili con il minimo possibile di materiali inquinanti']


@bot.event
async def on_ready():
    print(f'Hai fatto l\'accesso come {bot.user}')


@bot.command('recycleinit')
async def recycleinit(ctx):
    ## bioinit lista ogni commando della sezione 
    biocommands = ["howtorecycle", "howtoreduce", "howtoreuse", "howtopractices", "usertip", "quiz", "addtip", "respondtoquiz"]
    await ctx.send(f"i comandi della sezione recycle del bot sono {biocommands}")

## come riciclare

@bot.command('howtorecycle')
async def howtorecycle(ctx):
    await ctx.send(recycleinstruction)

## come ridurre

@bot.command('howtoreduce')
async def howtoreduce(ctx):
    await ctx.send(reduceinstruction)

#come riusare

@bot.command("howtoreuse")
async def howtoreduce(ctx):
    await ctx.send(reduceinstruction)

#pratiche

@bot.command("howtopractices")
async def howtoreduce(ctx):
    await ctx.send(practices)

@bot.command("usertip")
async def usertip(ctx):
    await ctx.send(usertips)

@bot.command("quiz")
async def quiz(ctx):
    global qualedomanda
    qualedomanda = random.randint(0, 9)
    await ctx.send(quiz_rifiuti[qualedomanda]["domanda"])

@bot.command("respondtoquiz")
async def respondtoquiz(ctx, *, response):
    global totalpoints
    risposta_corretta = quiz_rifiuti[qualedomanda]["risposta"]
    risposta_pulita = response
    
    if risposta_pulita == risposta_corretta.lower():
        await ctx.send("Risposta giusta!")
        totalpoints =+ 10
        print(totalpoints)
    else:
        await ctx.send(f"Risposta sbagliata! Quella giusta era: {risposta_corretta}")

@bot.command("addtip")
async def addtip(ctx, tip):
    global totalpoints
    if totalpoints >= 100:
        usertips.append(tip)
        totalpoints =- 100
        await ctx.send("regola aggiunta!")
        return
    else:
        await ctx.send("Non hai abbastanza punti per ora!")

bot.run(secret)
