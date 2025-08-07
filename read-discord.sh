#!/bin/bash
# Read messages from Discord users
# Usage: read-discord.sh

COMM_FILE="/Users/kshitiz/MultiAgent/Tmux-Orchestrator/discord-comm.json"

if [ ! -f "$COMM_FILE" ]; then
  echo "No messages from Discord"
  exit 0
fi

# Check for unread messages from Discord users
UNREAD_COUNT=$(jq '[.messages[] | select(.from == "discord_user" and .status == "unread")] | length' "$COMM_FILE")

if [ "$UNREAD_COUNT" -eq 0 ]; then
  echo "No new messages from Discord"
  exit 0
fi

echo "=== DISCORD MESSAGES ($UNREAD_COUNT new) ==="
echo ""

# Display unread Discord messages
jq -r '.messages[] | select(.from == "discord_user" and .status == "unread") | "[\\(.type)] \\(.timestamp) from \\(.discord_user)
\\(.content)
---"' "$COMM_FILE"

echo ""
echo "=== END MESSAGES ==="

# Mark Discord user messages as read
jq '.messages = [.messages[] | if (.from == "discord_user" and .status == "unread") then .status = "read" else . end]' "$COMM_FILE" > "$COMM_FILE.tmp" && mv "$COMM_FILE.tmp" "$COMM_FILE"

echo ""
echo "✅ All Discord messages marked as read."