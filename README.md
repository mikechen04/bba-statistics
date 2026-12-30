# BBA Statistics Bot

A Discord bot for MCC Island **Battle Box Arena** stats.

## Features

- **`/bbastats [username] [display] [period]`** — your (or another player's) BBA stats as an image card, with hours played, rank/percentile badges, and gold stars on stats that meet "Expert" LFG requirements. `period` is `s6 off-season` (default, 25+ games), `season6` (final), `s5 off-season` (final), `season5` (final), `s4 off-season` (final), `season4` (final), or `lifetime`.
- **`/bbaradar [username1] [username2] [period]`** — radar profile for one player, or an overlap compare of two (fragging, sustain, team play, consistency, placement, economy). Same `period` options as `/bbastats`.
- **`/bbalb stat [username] [period]`** — top 10 tracked players for a specific BBA stat (kills, WLR, coins per game, etc.). Requires 50+ games in Season 6 and 100+ games in other periods. If a username is given (or you're linked) and they're outside the top 10, their rank is shown at the bottom. Same `period` options as `/bbastats`.
- **`/bbaparty [username]`** — shows who a player is partied up with as an image card, or that they're solo queuing.
- **`/link username`** — link your Discord account to an MC username so you can omit `username` above.
- **`/unlink`** — remove your linked account.
- **`/myhistory [count]`** — owner-only DM command that reads uploaded local match history from your in-game mod (`count` 1-10).
- **User DMs** — anyone DMing the bot (e.g. VIP custom-name requests) is saved and forwarded to the owner. The owner can also DM `inbox` to list recent ones.

## Tracking notes

Season / off-season stats are lifetime totals minus a frozen start baseline. When a new period opens, the bot refreshes every player already in its local cache from the MCC API before locking baselines, then keeps refreshing that full known-player list every 6 hours so period boards move without each person running a command.

## How to run

1. Install dependencies:

   ```
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and fill in `DISCORD_TOKEN` and `MCC_API_KEY` (and optionally `CONTACT_INFO`, `DEV_GUILD_ID`, `OWNER_DISCORD_ID`, `MATCH_HISTORY_PATH`).

3. Run it:

   ```
   python bot.py
   ```
