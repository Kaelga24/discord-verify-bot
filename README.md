# Discord Verify Bot

Simple Discord bot that assigns a role when users click a Verify button. Designed to protect servers against bots and spam.

## Features

- ✅ One-click verification via button
- 🪄 **Auto-creates the verify role if it doesn't exist** — no manual role setup or hierarchy dragging required
- 🔄 Auto-posts verify panel on startup
- 🧹 Cleans up old verify panels before posting
- 📌 Attempts to pin the verify panel
- ⚡ Slash command sync support

## Why auto-create the role?

Discord's role hierarchy means a bot can only assign roles that sit **below** its own highest role. If you point the bot at a pre-existing role (e.g. `member`) that is at the same or higher position, assignment fails with `403 Forbidden` — and you'd normally have to manually drag the bot's role above it in Server Settings.

This bot sidesteps that entirely: if the configured `VERIFY_ROLE` doesn't exist, the bot **creates it itself**. A role created by the bot is automatically placed directly below the bot's own role, so the bot always has permission to assign it. The only requirement is that the bot has the **Manage Roles** permission.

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
DISCORD_BOT_TOKEN=your_b...n### 3. Run

```bash
# Install dependency
pip install discord.py python-dotenv

# Run
python3 bot.py

# Or with PM2
pm2 start bot.py --interpreter python3 --name verify-bot
```

That's it. The bot will create the `Verified` role on first use if it's missing — no need to pre-create roles or touch the role hierarchy.

## Commands

| Command | Description |
|---------|-------------|
| `!verify_panel` | Post verify panel in current channel |
| `!sync` | Force re-sync slash commands |

## Permissions Needed

The bot needs these permissions:
- **View Channel** — to read the welcome channel
- **Send Messages** — to post the verify panel
- **Embed Links** — to send embeds
- **Manage Roles** — to create + assign the verify role
- **Manage Messages** *(optional)* — to delete old panels and pin

## Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| `Cannot create role. Bot needs Manage Roles` | Bot lacks Manage Roles | Server Settings → Roles → bot's role → enable **Manage Roles** |
| `Bot cannot assign role` | Target role above bot's role | Use the auto-created role, or move the bot's role higher |
| `Missing Access` on panel post | Bot can't see the channel | Grant the bot **View Channel** on the welcome channel |

## License

MIT
