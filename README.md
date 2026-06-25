# Discord Verify Bot

Simple Discord bot that assigns a role when users click a Verify button. Designed to protect servers against bots and spam.

## Features

- ✅ One-click verification via button
- 🔄 Auto-posts verify panel on startup
- 🧹 Cleans up old verify panels before posting
- 📌 Attempts to pin the verify panel
- ⚡ Slash command sync support

## Setup

### 1. Create Discord Bot

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Create New Application → Bot → Copy token
3. Enable **Server Members Intent** and **Message Content Intent**
4. Invite bot with `bot` + `applications.commands` scopes and **Manage Roles** permission

### 2. Configure

```bash
cp .env.example .env
```

Edit `.env`:

```env
DISCORD_BOT_TOKEN=your_bot_token_here
GUILD_ID=your_server_id
VERIFY_ROLE=Member
WELCOME_CHANNEL_ID=channel_id_for_verify_panel
```

### 3. Role Hierarchy

**Important:** The bot's role must be **above** the verify role in Server Settings → Roles. Otherwise it cannot assign the role.

### 4. Run

```bash
# Install dependency
pip install discord.py python-dotenv

# Run
python3 bot.py

# Or with PM2
pm2 start bot.py --interpreter python3 --name verify-bot
```

## Commands

| Command | Description |
|---------|-------------|
| `!verify_panel` | Post verify panel in current channel |
| `!sync` | Force re-sync slash commands |

## Permissions Needed

The bot needs these permissions (or Administrator):
- **View Channel** — to read the welcome channel
- **Send Messages** — to post the verify panel
- **Embed Links** — to send embeds
- **Manage Roles** — to assign the verify role
- **Manage Messages** — to delete old panels and pin

## License

MIT
