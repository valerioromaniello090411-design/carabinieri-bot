const { Client, GatewayIntentBits, EmbedBuilder, ActivityType } = require('discord.js');
const { exec } = require('child_process');
const fs = require('fs');
const os = require('os');

// ========== CONFIGURAZIONE ==========
const TOKEN = process.env.DISCORD_TOKEN || "IL_TUO_TOKEN_QUI"; // Usa variabile d'ambiente
const PREFIX = '!';
const AUTO_RESTART_HOURS = 6; // Ogni quante ore auto-restart (0 per disattivare)
const STATUS_CHECK_MINUTES = 5; // Ogni quanti minuti controlla lo status

// ========== CREAZIONE CLIENT ==========
const client = new Client({ 
    intents: [
        GatewayIntentBits.Guilds,
        GatewayIntentBits.GuildMessages,
        GatewayIntentBits.MessageContent,
        GatewayIntentBits.GuildMembers
    ] 
});

// ========== VARIABILI STATO ==========
let startTime = Date.now();
let messageCount = 0;
let uptimeInterval;
let statusInterval;

// ========== FUNZIONE FORMATTA UPTIME ==========
function formatUptime(ms) {
    const seconds = Math.floor((ms / 1000) % 60);
    const minutes = Math.floor((ms / (1000 * 60)) % 60);
    const hours = Math.floor((ms / (1000 * 60 * 60)) % 24);
    const days = Math.floor(ms / (1000 * 60 * 60 * 24));
    
    return `${days}g ${hours}h ${minutes}m ${seconds}s`;
}

// ========== FUNZIONE AUTO-RESTART ==========
function setupAutoRestart() {
    if (AUTO_RESTART_HOURS > 0) {
        const restartMs = AUTO_RESTART_HOURS * 60 * 60 * 1000;
        console.log(`[AUTO-RESTART] Configurato per ${AUTO_RESTART_HOURS} ore (${restartMs}ms)`);
        
        setTimeout(() => {
            console.log('[AUTO-RESTART] Riavvio programmato in corso...');
            gracefulShutdown('Auto-restart programmato');
        }, restartMs);
    }
}

// ========== FUNZIONE STATUS CHECK ==========
function setupStatusCheck() {
    statusInterval = setInterval(() => {
        const memory = process.memoryUsage();
        const memoryMB = Math.round(memory.heapUsed / 1024 / 1024);
        const uptime = Date.now() - startTime;
        
        console.log(`[STATUS] Uptime: ${formatUptime(uptime)} | RAM: ${memoryMB}MB | Messaggi: ${messageCount}`);
        
        // Cambia status ogni volta
        const activities = [
            { name: `${client.guilds.cache.size} server`, type: ActivityType.Watching },
            { name: `${messageCount} messaggi`, type: ActivityType.Listening },
            { name: `Uptime: ${formatUptime(uptime)}`, type: ActivityType.Playing },
            { name: '!help per comandi', type: ActivityType.Playing }
        ];
        
        const randomActivity = activities[Math.floor(Math.random() * activities.length)];
        client.user.setActivity(randomActivity);
        
    }, STATUS_CHECK_MINUTES * 60 * 1000);
}

// ========== FUNZIONE SHUTDOWN PULITO ==========
function gracefulShutdown(reason = 'Riavvio manuale') {
    console.log(`[SHUTDOWN] ${reason} in corso...`);
    
    // Invia messaggio a un canale specifico se configurato
    const logChannelId = 'ID_CANALE_LOG'; // Sostituisci con ID canale reale
    const logChannel =
è ma devco fare un altro file o mi riscrivi tutto il bot?
Devi aggiungere questi pezzi al tuo bot esistente! Non rifare tutto da zero.

📁 STRUTTURA DEI FILE:
text
tuo-bot/
├── bot.js              # Il tuo bot principale (GIA' ESISTENTE)
├── keepalive.js        # File SEPARATO per il keep-alive (NUOVO)
└── package.json
🔧 OPZIONE 1: FILE SEPARATO keepalive.js (RACCOMANDATO)
Crea un file keepalive.js nella stessa cartella del bot:

javascript
// keepalive.js
const http = require('http');
const express = require('express');
const app = express();

// Porta di default per Railway/Render
const PORT = process.env.PORT || 3000;

// Route base
app.get('/', (req, res) => {
    res.send('🤖 Bot Carabinieri Online - Keep Alive Attivo');
});

// Route per check status
app.get('/status', (req, res) => {
    const uptime = process.uptime();
    const memory = process.memoryUsage();
    
    res.json({
        status: 'online',
        uptime: `${Math.floor(uptime / 60)} minuti`,
        memory: `${Math.round(memory.heapUsed / 1024 / 1024)}MB`,
        timestamp: new Date().toISOString()
    });
});

// Avvia server
const server = app.listen(PORT, () => {
    console.log(`✅ Keep-alive server attivo su porta ${PORT}`);
    console.log(`🌐 URL: http://localhost:${PORT}`);
});

// Ping automatico per evitare sleep
setInterval(() => {
    fetch(`http://localhost:${PORT}/status`)
        .then(() => console.log('🔄 Ping auto-eseguito:', new Date().toLocaleTimeString()))
        .catch(err => console.log('⚠️ Ping fallito:', err.message));
}, 5 * 60 * 1000); // Ogni 5 minuti

module.exports = server;
✨ OPZIONE 2: MODIFICA IL TUO bot.js ESISTENTE
Aggiungi solo queste righe in cima o in fondo al tuo bot.js:

javascript
// === AGGIUNGI QUESTE RIGHE AL TUO bot.js ===

// 1. Importa http/express (se non già presente
aspe ti invio il cod in js che è del bot cosi lo aggiungi tu
Perfetto! Inviami il codice del tuo bot in JavaScript e io:

Lo analizzo per vedere la struttura

Aggiungo SOLO le funzioni di keep-alive/auto-restart

Mantengo intatto tutto il tuo codice esistente

Ti rimando il codice completo e aggiornato

Così non perdi nulla del tuo lavoro e aggiungi solo le funzionalità di 24/7.

Incolla qui il codice del tuo bot.js o dimmi se preferisci inviarlo in altro modo! 🚀

import discord
from discord.ext import commands
import sqlite3
import json
import asyncio
import os
from datetime import datetime
from discord.ui import Button, View

# Configurazione
with open('config.json', 'r') as f:
    config = json.load(f)

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Database
def init_db():
    os.makedirs('data', exist_ok=True)
    conn = sqlite3.connect('data/servizi.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS servizi (
        user_id TEXT PRIMARY KEY,
        user_name TEXT,
        start_time TEXT,
        in_servizio INTEGER DEFAULT 0
    )''')
    conn.commit()
    conn.close()

# Quando il bot è pronto
@bot.event
async def on_ready():
    print(f'✅ Bot {bot.user} è online!')
    print(f'🎯 Sistema con 2 PULSANTI pronto!')
    print(f'🔄 Reset con: !reset')
    
    # Crea i pulsanti quando il bot si avvia
    await create_buttons()

async def create_buttons():
    """Crea e invia i due pulsanti"""
    for guild in bot.guilds:
        for channel in guild.text_channels:
            if channel.name == "servizi-attivi" or channel.name == "comandi":
                await send_buttons(channel)

async def send_buttons(channel):
    """Invia i due pulsanti in un canale"""
    
    # Pulsante ENTRASERVIZIO
    button_entra = Button(
        label="🎖️ ENTRA IN SERVIZIO",
        style=discord.ButtonStyle.green,
        emoji="▶️",
        custom_id="entra_servizio"
    )
    
    # Pulsante ESCISERVIZIO
    button_esci = Button(
        label="🛑 ESCI DAL SERVIZIO",
        style=discord.ButtonStyle.red,
        emoji="⏹️",
        custom_id="esci_servizio"
    )
    
    # Funzione quando si clicca ENTRASERVIZIO
    async def button_entra_callback(interaction):
        user_id = str(interaction.user.id)
        user_name = interaction.user.display_name
        
        conn = sqlite3.connect('data/servizi.db')
        c = conn.cursor()
        c.execute("SELECT * FROM servizi WHERE user_id=?", (user_id,))
        user = c.fetchone()
        
        if user and user[3] == 1:
            await interaction.response.send_message(
                f"❌ {interaction.user.mention} Sei già in servizio!",
                ephemeral=True
            )
            conn.close()
            return
        
        start_time = datetime.now()
        start_str = start_time.strftime("%Y-%m-%d %H:%M:%S")
        
        if user:
            c.execute("UPDATE servizi SET start_time=?, in_servizio=1 WHERE user_id=?", 
                     (start_str, user_id))
        else:
            c.execute("INSERT INTO servizi (user_id, user_name, start_time, in_servizio) VALUES (?, ?, ?, 1)",
                     (user_id, user_name, start_str))
        
        conn.commit()
        conn.close()
        
        # Crea embed con timer
        embed = discord.Embed(
            title=f"🎖️ {user_name} IN SERVIZIO",
            description=f"**Carabiniere:** {user_name}",
            color=0x00ff00,
            timestamp=datetime.now()
        )
        embed.add_field(name="⏰ Inizio", value=start_time.strftime("%H:%M:%S"), inline=True)
        embed.add_field(name="🕐 Durata", value="**0h 0m**", inline=True)
        embed.add_field(name="📊 Stato", value="🟢 **ATTIVO**", inline=True)
        
        msg = await interaction.response.send_message(embed=embed)
        
        # Avvia timer
        if isinstance(msg, discord.InteractionResponse):
            msg = await msg.original_response()
        
        asyncio.create_task(update_timer(msg.id, interaction.channel_id, user_id, start_time))
    
    # Funzione quando si clicca ESCISERVIZIO
    async def button_esci_callback(interaction):
        user_id = str(interaction.user.id)
        user_name = interaction.user.display_name
        
        conn = sqlite3.connect('data/servizi.db')
        c = conn.cursor()
        c.execute("SELECT start_time FROM servizi WHERE user_id=? AND in_servizio=1", (user_id,))
        result = c.fetchone()
        
        if not result:
            await interaction.response.send_message(
                f"❌ {interaction.user.mention} Non sei in servizio!",
                ephemeral=True
            )
            conn.close()
            return
        
        start_time = datetime.strptime(result[0], "%Y-%m-%d %H:%M:%S")
        end_time = datetime.now()
        duration = end_time - start_time
        ore = duration.seconds // 3600
        minuti = (duration.seconds % 3600) // 60
        
        c.execute("UPDATE servizi SET in_servizio=0 WHERE user_id=?", (user_id,))
        conn.commit()
        conn.close()
        
        embed = discord.Embed(
            title="✅ SERVIZIO CONCLUSO",
            color=0xffa500,
            timestamp=end_time
        )
        embed.add_field(name="👤 Carabiniere", value=user_name, inline=True)
        embed.add_field(name="⏰ Durata", value=f"{ore}h {minuti}m", inline=True)
        embed.add_field(name="📊 Stato", value="🔴 TERMINATO", inline=True)
        
        await interaction.response.send_message(embed=embed)
    
    # Assegna le funzioni ai pulsanti
    button_entra.callback = button_entra_callback
    button_esci.callback = button_esci_callback
    
    # Crea la vista con i due pulsanti
    view = View(timeout=None)
    view.add_item(button_entra)
    view.add_item(button_esci)
    
    # Invia il messaggio con i pulsanti
    embed = discord.Embed(
        title="🎖️ CONTROLLO SERVIZIO CARABINIERI",
        description="**Clicca su un pulsante per gestire il servizio**",
        color=0x00008b,
        timestamp=datetime.now()
    )
    embed.add_field(name="▶️ ENTRA IN SERVIZIO", value="Inizia il servizio con timer LIVE\nMostra nome e durata in tempo reale", inline=False)
    embed.add_field(name="⏹️ ESCI DAL SERVIZIO", value="Termina il servizio e mostra durata totale", inline=False)
    embed.add_field(name="⚠️ RESET", value="Usa `!reset` per azzerare tutto (canale bloccato)", inline=False)
    
    # Cancella vecchi messaggi del bot
    async for message in channel.history(limit=10):
        if message.author == bot.user and "CONTROLLO SERVIZIO" in message.content:
            await message.delete()
    
    await channel.send(embed=embed, view=view)

# Timer update
async def update_timer(msg_id, channel_id, user_id, start_time):
    while True:
        try:
            conn = sqlite3.connect('data/servizi.db')
            c = conn.cursor()
            c.execute("SELECT user_name, in_servizio FROM servizi WHERE user_id=?", (user_id,))
            result = c.fetchone()
            conn.close()
            
            if not result or result[1] == 0:
                break
            
            user_name = result[0]
            now = datetime.now()
            duration = now - start_time
            ore = duration.seconds // 3600
            minuti = (duration.seconds % 3600) // 60
            
            embed = discord.Embed(
                title=f"🎖️ {user_name} IN SERVIZIO",
                description=f"**Carabiniere:** {user_name}",
                color=0x00ff00,
                timestamp=now
            )
            embed.add_field(name="⏰ Inizio", value=start_time.strftime("%H:%M:%S"), inline=True)
            embed.add_field(name="🕐 Durata", value=f"**{ore}h {minuti}m**", inline=True)
            embed.add_field(name="📊 Stato", value="🟢 **ATTIVO**", inline=True)
            
            # Aggiorna messaggio
            channel = bot.get_channel(channel_id)
            if channel:
                try:
                    message = await channel.fetch_message(msg_id)
                    await message.edit(embed=embed)
                except:
                    break
            
            await asyncio.sleep(60)  # Aggiorna ogni minuto
            
        except Exception as e:
            print(f"Errore timer: {e}")
            break

# COMANDO RESET (solo per canale bloccato)
@bot.command()
async def reset(ctx):
    """Resetta TUTTO il database"""
    conn = sqlite3.connect('data/servizi.db')
    c = conn.cursor()
    
    # Cancella tutto
    c.execute("DELETE FROM servizi")
    conn.commit()
    conn.close()
    
    # Messaggio di conferma
    embed = discord.Embed(
        title="🔄 RESET COMPLETO",
        description="**Tutti i dati sono stati resettati!**",
        color=0xff0000,
        timestamp=datetime.now()
    )
    embed.add_field(name="✅ Azzerato", value="Tutti i servizi", inline=True)
    embed.add_field(name="📊 Stato", value="Database vuoto", inline=True)
    embed.add_field(name="👤 Richiesto da", value=ctx.author.display_name, inline=True)
    
    await ctx.send(embed=embed)
    print(f"🔁 Reset eseguito da {ctx.author.name}")

# COMANDO PER RICREARE I PULSANTI
@bot.command()
async def buttons(ctx):
    """Ricrea i pulsanti in questo canale"""
    await send_buttons(ctx.channel)
    await ctx.send("✅ Pulsanti ricreati!", delete_after=3)

# COMANDO PER VEDERE CHI È IN SERVIZIO
@bot.command()
async def servizi(ctx):
    """Mostra chi è in servizio"""
    conn = sqlite3.connect('data/servizi.db')
    c = conn.cursor()
    
    c.execute("SELECT user_name, start_time FROM servizi WHERE in_servizio=1")
    risultati = c.fetchall()
    conn.close()
    
    if risultati:
        embed = discord.Embed(
            title="🎖️ CARABINIERI IN SERVIZIO",
            color=0x00ff00,
            timestamp=datetime.now()
        )
        
        for nome, inizio in risultati:
            start = datetime.strptime(inizio, "%Y-%m-%d %H:%M:%S")
            now = datetime.now()
            durata = now - start
            ore = durata.seconds // 3600
            minuti = (durata.seconds % 3600) // 60
            
            embed.add_field(
                name=nome,
                value=f"{ore}h {minuti}m",
                inline=True
            )
        
        embed.set_footer(text=f"Totale: {len(risultati)} in servizio")
    else:
        embed = discord.Embed(
            title="🎖️ SERVIZI",
            description="Nessun carabiniere in servizio",
            color=0x808080
        )
    
    await ctx.send(embed=embed)

# COMANDO PING
@bot.command()
async def ping(ctx):
    """Controlla se il bot è online"""
    await ctx.send(f"🏓 Pong! Bot online 24/7 - {round(bot.latency * 1000)}ms")

# Avvio bot
if __name__ == "__main__":
    init_db()
    bot.run(config['MTQ2MjgxOTkyMzU0OTIyOTA2Ng.GM04vP.GKoo_ILpcxwum-gv1sgEhjcpSuIRykT13ZQdhM'])
