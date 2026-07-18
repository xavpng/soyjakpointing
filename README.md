# Overlay Bot — Setup Guide (no coding experience needed)

This bot adds a `/overlay` command to Discord. Anyone in any server the bot
has joined can type `/overlay` and attach a picture — the bot pastes your
chosen overlay image on top and sends the result back.

Follow these steps in order. It looks long, but it's all clicking buttons
and copy-pasting — should take about 15-20 minutes the first time.

---

## Part 1 — Create the bot on Discord's website

1. Go to https://discord.com/developers/applications and log in with your
   Discord account.
2. Click **"New Application"** (top right), give it a name (e.g. "Overlay
   Bot"), agree to the terms, click **Create**.
3. In the left sidebar, click **"Bot"**.
4. Click **"Reset Token"** (or "Add Bot" if prompted first), confirm, then
   click **"Copy"** to copy the token. **Keep this secret** — it's like a
   password. You'll paste it into the `.env` file in Part 3.
5. Still on the Bot page, scroll down and make sure **"Public Bot"** is
   toggled the way you want (on = anyone can invite it to their server,
   off = only you can add it).
6. In the left sidebar, click **"OAuth2"** → **"URL Generator"**.
   - Under **Scopes**, check: `bot` and `applications.commands`
   - Under **Bot Permissions** (appears once you check "bot"), check:
     `Send Messages`, `Attach Files`, `Read Message History`,
     `Use Slash Commands`
7. Copy the generated URL at the bottom, paste it into your browser, and
   choose the server you want to add the bot to. (Repeat this step for
   every server you want it in — one invite link works for any server
   you have "Manage Server" permission on.)

## Part 2 — Get the files ready

1. Download the `overlay-bot` folder I gave you.
2. Add your overlay image into that same folder, and **rename it to
   exactly `overlay.png`** (must be a PNG; if it has a transparent
   background, even better — that way it won't fully cover the photo).

## Part 3 — Add your bot token

1. Inside the folder, find `.env.example`.
2. Make a copy of it and rename the copy to exactly `.env` (just remove
   `.example`).
3. Open `.env` in any text editor (Notepad is fine) and replace
   `paste_your_bot_token_here` with the token you copied in Part 1, step 4.
4. Save the file.

## Part 4 — Install Python (one-time)

1. Download Python from https://www.python.org/downloads/ (any recent
   version works). During install on Windows, **check the box that says
   "Add Python to PATH"**.

## Part 5 — Install the bot's dependencies

1. Open a terminal / command prompt in the `overlay-bot` folder:
   - **Windows**: open the folder in File Explorer, click the address bar,
     type `cmd`, press Enter.
   - **Mac**: open Terminal, type `cd ` (with a space), drag the folder
     into the terminal window, press Enter.
2. Run:
   ```
   pip install -r requirements.txt
   ```

## Part 6 — Run the bot

In the same terminal, run:
```
python bot.py
```
You should see `Logged in as YourBotName — bot is online!`. Leave this
window open — the bot only works while this is running.

## Part 7 — Try it out

In any server where you added the bot, type `/overlay` in a chat box,
attach an image when prompted, and press Enter. Give it a couple seconds —
it'll reply with your image, overlay applied.

---

## Keeping it running 24/7

Right now the bot only works while `python bot.py` is running on your
computer. If you want it online all the time (even when your computer is
off), you'll need to host it somewhere. Easy beginner-friendly options:
- **Railway.app** or **Render.com** — free/cheap tiers, upload this same
  folder, set the `DISCORD_TOKEN` environment variable in their dashboard,
  and they keep it running for you.
- A cheap VPS (e.g. DigitalOcean) if you want more control.

Happy to walk you through deploying to one of these if you'd like — just
ask.

## Troubleshooting

- **"No bot token found"** → you didn't create the `.env` file correctly,
  or forgot to remove `.example` from the filename.
- **The overlay looks stretched/distorted** → that's because the bot
  resizes your overlay to match each photo's exact dimensions. Let me know
  if you'd rather it keep the overlay's original proportions and just
  center it — I can adjust the code for that.
- **`/overlay` doesn't show up in Discord** → wait a minute or two after
  first starting the bot (Discord can take a moment to register new slash
  commands), or try restarting your Discord client.
