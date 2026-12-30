# VidHoarder

Telegram bot for downloading social media videos.

## Running It

1. Ask [BotFather](https://t.me/BotFather) to create a new bot for you, and copy its token.

2. On your environment of choice, set the `TOKEN` env var as the provided token

3. Set the `ALLOWED_USERS` env var to the comma-separated Telegram usernames that can use the bot (case-sensitive, no spaces)

4. Run it as a regular python script

    python main.py

### With Docker Compose

1. Create a `.env` file with `TOKEN` and `ALLOWED_USERS`

2. Create `cookies.txt` (Netscape format). If you don't need cookies, it still needs the header:

       echo "# Netscape HTTP Cookie File" > cookies.txt

3. Start it

       docker compose up -d

## Usage

1. Add your bot as a friend on Telegram

2. Simply drop a social media link on its chat and wait the response
