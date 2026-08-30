# TASK 07: Dank Memer Discord Bot

A **One Piece-themed Discord bot** built with Python using `discord.py`. The bot brings the Grand Line to your server with dynamic anime API discovery commands, a persistent SQLite economy system, interactive raiding/trading mechanics.

---

##  Features

###  1. Discovery & Lore (`!logpose`)
* **Randomized Grand Line Discovery**: Random message in  the log pose by fetch data from external APIs (`api-onepiece.com` & `onepieceapi.com`).
* **Characters**: Displays pirate names, job roles, age, height, and active bounties.
* **Devil Fruits**: Displays Devil Fruit names, descriptions, types (Paramecia, Zoan, Logia), and rendered thumbnails.
* **Islands & Locations**: gives Grand Line intel including island names and sea regions


###  2. Economy & Bounty System (`cogs/economy.py`)
* **`!bounty`**: Check your current pirate bounty (balance in Berries **₿**).
* **`!setsail`**: Sail out on daily voyages to collect random Berry rewards with an exact **24-hour remaining cooldown timer**.
* **`!trade <@user> <amount>`**: Transfer Berries to member  with balance checks.
* **`!raid <@user>`**:  Attempt to raid a rival crew’s stash chance based have cooldown time for each raid 
* **`!worstgeneration`**: display the server leaderboard ranking the top 5 richest pirates on the server.

### ⚔️3. Fun & Server Engagement
* **`!roast <@user>`**: Fire off anime-themed insults with your discord members

---

##  Project Structure

```text
discord_bot/
│── cogs/
│   ├── fun.py          # Logpose API commands & roast features
│   └── economy.py      # Bounty, setsail, trade, raid & leaderboards
│── bot.py              # Main bot entry point & cog loader
│── database.py         # SQLite connection & helper methods
│── database.db         # Persistent SQLite database file
│── .env                # Environment variables (Discord Bot Token)
│── requirements.txt    # Required python dependencies
└── README.md           # Project documentation
