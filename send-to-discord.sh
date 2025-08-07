#!/bin/bash
# Send message to Discord from orchestrator
# Usage: send-to-discord.sh <message_type> <message_content>

if [ $# -lt 2 ]; then
    echo "Usage: $0 <message_type> <message_content>"
    echo "Example: $0 STATUS 'All agents running smoothly'"
    echo "Types: STATUS, ALERT, RESPONSE, UPDATE"
    exit 1
fi

MESSAGE_TYPE="$1"
shift
MESSAGE_CONTENT="$*"
COMM_FILE="/Users/kshitiz/MultiAgent/Tmux-Orchestrator/discord-comm.json"

# Generate unique ID
MSG_ID="msg_$(date +%s)"

# Create properly formatted message
NEW_MESSAGE=$(cat <<EOF
{
  "id": "$MSG_ID",
  "from": "orchestrator",
  "discord_user": "orchestrator",
  "timestamp": "$(date -Iseconds)",
  "type": "$MESSAGE_TYPE",
  "content": "$MESSAGE_CONTENT",
  "status": "unread",
  "channel_id": "orchestrator"
}
EOF
)

# Initialize comm file if it doesn't exist
if [ ! -f "$COMM_FILE" ]; then
  echo '{"messages": []}' > "$COMM_FILE"
fi

# Use jq to properly append message
VALIDATED_MSG=$(echo "$NEW_MESSAGE" | jq '.')
jq --argjson msg "$VALIDATED_MSG" '.messages += [$msg]' "$COMM_FILE" > "$COMM_FILE.tmp" && mv "$COMM_FILE.tmp" "$COMM_FILE"

echo "Message sent to Discord: [$MESSAGE_TYPE] $MESSAGE_CONTENT"