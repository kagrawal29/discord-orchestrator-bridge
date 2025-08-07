# Discord Bridge Setup Guide

## Prerequisites
- Python 3.8+
- Discord Developer Account
- Tmux Orchestrator running

## Step 1: Create Discord Bot

1. Go to https://discord.com/developers/applications
2. Click "New Application"
3. Name it "Tmux Orchestrator Bot"
4. Go to Bot section
5. Click "Add Bot"
6. Copy the bot token

## Step 2: Add Bot to Server

1. In OAuth2 > URL Generator
2. Select scopes: `bot`, `messages.read`
3. Select permissions:
   - Send Messages
   - Read Message History
   - Add Reactions
   - Embed Links
4. Copy generated URL and open in browser
5. Select your server and authorize

## Step 3: Configure Environment

```bash
cd /Users/kshitiz/MultiAgent/Tmux-Orchestrator/discord
cp .env.example .env
```

Edit `.env`:
```
DISCORD_TOKEN=your_bot_token_here
DISCORD_CHANNEL_ID=your_channel_id_here
```

To get channel ID:
1. Enable Developer Mode in Discord settings
2. Right-click channel > Copy ID

## Step 4: Install Dependencies

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Step 5: Start Bot

```bash
python discord_bot.py
```

## Step 6: Test Communication

### From Discord:
```
!orchestrator status
!orchestrator list-sessions
```

### From Orchestrator:
```bash
./discord/send-to-discord.sh STATUS "Bot connected successfully"
```

## Troubleshooting

### Bot not responding
- Check bot has permissions in channel
- Verify CHANNEL_ID is correct
- Check bot is online in Discord

### Messages not syncing
- Ensure discord-comm.json exists
- Check file permissions
- Verify paths in scripts