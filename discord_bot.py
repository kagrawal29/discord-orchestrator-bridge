#!/usr/bin/env python3
"""
Discord Bot for Tmux Orchestrator Bridge
Handles bidirectional communication between Discord and the orchestrator
"""

import discord
import json
import asyncio
import os
from datetime import datetime
from discord.ext import commands, tasks
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
CHANNEL_ID = int(os.getenv('DISCORD_CHANNEL_ID', 0))
COMM_FILE = Path('../discord-comm.json')

# Bot setup
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

def load_messages():
    """Load messages from discord-comm.json"""
    if not COMM_FILE.exists():
        return {"messages": []}
    
    with open(COMM_FILE, 'r') as f:
        return json.load(f)

def save_messages(data):
    """Save messages to discord-comm.json"""
    with open(COMM_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def add_message(from_user, discord_user, msg_type, content, channel_id):
    """Add a new message to the queue"""
    data = load_messages()
    
    new_message = {
        "id": f"msg_{int(datetime.now().timestamp())}",
        "from": from_user,
        "discord_user": discord_user,
        "timestamp": datetime.now().isoformat(),
        "type": msg_type,
        "content": content,
        "status": "unread",
        "channel_id": str(channel_id)
    }
    
    data["messages"].append(new_message)
    save_messages(data)
    
    return new_message

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    check_orchestrator_messages.start()

@bot.command(name='orchestrator', aliases=['orch', 'o'])
async def orchestrator_command(ctx, *args):
    """Handle orchestrator commands from Discord"""
    if ctx.channel.id != CHANNEL_ID:
        return
    
    if not args:
        await ctx.send("Usage: !orchestrator <command>")
        return
    
    command = ' '.join(args)
    
    # Add message to queue
    add_message(
        from_user="discord_user",
        discord_user=f"@{ctx.author.name}",
        msg_type="COMMAND",
        content=command,
        channel_id=ctx.channel.id
    )
    
    await ctx.message.add_reaction('✅')
    await ctx.send(f"Command sent to orchestrator: `{command}`")

@tasks.loop(seconds=5)
async def check_orchestrator_messages():
    """Check for new messages from orchestrator"""
    channel = bot.get_channel(CHANNEL_ID)
    if not channel:
        return
    
    data = load_messages()
    updated = False
    
    for message in data["messages"]:
        if message["from"] == "orchestrator" and message["status"] == "unread":
            # Send to Discord
            embed = discord.Embed(
                title=f"Orchestrator {message['type']}",
                description=message['content'],
                color=discord.Color.blue(),
                timestamp=datetime.fromisoformat(message['timestamp'])
            )
            
            await channel.send(embed=embed)
            
            # Mark as read
            message["status"] = "read"
            updated = True
    
    if updated:
        save_messages(data)

@bot.command(name='status')
async def status(ctx):
    """Check orchestrator bridge status"""
    if ctx.channel.id != CHANNEL_ID:
        return
    
    data = load_messages()
    unread_count = sum(1 for m in data["messages"] if m["status"] == "unread")
    total_count = len(data["messages"])
    
    embed = discord.Embed(
        title="Orchestrator Bridge Status",
        color=discord.Color.green()
    )
    embed.add_field(name="Total Messages", value=str(total_count), inline=True)
    embed.add_field(name="Unread", value=str(unread_count), inline=True)
    embed.add_field(name="Bridge Status", value="🟢 Active", inline=True)
    
    await ctx.send(embed=embed)

# Error handling
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return
    print(f"Error: {error}")

if __name__ == "__main__":
    if not DISCORD_TOKEN:
        print("ERROR: DISCORD_TOKEN not found in .env file")
        exit(1)
    
    if not CHANNEL_ID:
        print("ERROR: DISCORD_CHANNEL_ID not found in .env file")
        exit(1)
    
    # Initialize comm file if it doesn't exist
    if not COMM_FILE.exists():
        save_messages({"messages": []})
    
    bot.run(DISCORD_TOKEN)