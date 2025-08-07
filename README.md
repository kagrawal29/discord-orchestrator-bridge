# Discord ↔ Tmux Orchestrator Bridge

A bidirectional communication bridge that allows Discord users to interact with the Tmux Orchestrator system remotely.

## Architecture

```
Discord User → Discord Bot → discord-comm.json → Orchestrator
Orchestrator → discord-comm.json → Discord Bot → Discord User
```

## Features

- Send commands from Discord to Orchestrator
- Receive status updates in Discord channel
- File-based message queue (similar to Conductor pattern)
- Maintains hub-and-spoke communication model

## Components

### 1. Message Queue (`discord-comm.json`)
- Bidirectional message storage
- Tracks read/unread status
- Structured message format

### 2. Orchestrator Scripts
- `read-discord.sh` - Read messages from Discord
- `send-to-discord.sh` - Send messages to Discord

### 3. Discord Bot
- Monitors Discord channel for commands
- Writes user messages to discord-comm.json
- Polls for orchestrator responses
- Posts responses back to Discord

## Message Schema

```json
{
  "messages": [
    {
      "id": "msg_123456789",
      "from": "discord_user" | "orchestrator",
      "discord_user": "@username",
      "timestamp": "2025-01-01T12:00:00Z",
      "type": "COMMAND" | "STATUS" | "RESPONSE",
      "content": "Message content",
      "status": "unread" | "read",
      "channel_id": "discord_channel_id"
    }
  ]
}
```

## Usage

### From Discord
```
!orchestrator status
!orchestrator list-sessions
!orchestrator check frontend-pm
```

### From Orchestrator
```bash
# Send status update
./send-to-discord.sh "STATUS" "All agents running smoothly"

# Send alert
./send-to-discord.sh "ALERT" "Backend agent needs attention"
```

## Setup

1. Create Discord bot
2. Configure webhook URL
3. Set channel permissions
4. Start bot service
5. Initialize discord-comm.json

## Security

- Channel-specific permissions
- Rate limiting
- Command whitelisting
- User authentication