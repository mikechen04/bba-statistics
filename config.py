"""Centralized configuration loaded from environment variables (.env)."""
from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(override=True)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
CACHE_DIR = BASE_DIR / "cache"
FONTS_DIR = BASE_DIR / "render" / "fonts"

DATA_DIR.mkdir(exist_ok=True)
CACHE_DIR.mkdir(exist_ok=True)

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN", "")
DEV_GUILD_ID = os.getenv("DEV_GUILD_ID") or None

# Comma-separated Discord user IDs allowed to use the private DM "servers" command.
# If empty, falls back to the Discord application owner only.
_OWNER_RAW = os.getenv("OWNER_DISCORD_ID", "") or os.getenv("OWNER_DISCORD_IDS", "")
OWNER_DISCORD_IDS: set[int] = {
    int(piece.strip()) for piece in _OWNER_RAW.split(",") if piece.strip().isdigit()
}

MCC_API_KEY = os.getenv("MCC_API_KEY", "")
CONTACT_INFO = os.getenv("CONTACT_INFO", "unknown")
MCC_API_URL = "https://api.mccisland.net/graphql"
MCC_USER_AGENT = f"bba-statistics-discord-bot (contact: {CONTACT_INFO})"

DB_PATH = DATA_DIR / "bba.sqlite3"
MATCH_HISTORY_PATH = Path(os.getenv("MATCH_HISTORY_PATH", DATA_DIR / "battlebox-qol-match-history.json"))

GAME = "BATTLE_BOX_ARENA"

BOT_TIMEZONE = timezone(timedelta(hours=9), name="JST")

# US Eastern: EDT (UTC-4) during daylight saving, EST (UTC-5) after first Sunday in Nov.
# "6am EST" in season cutoffs means 6:00 AM Eastern that morning.
EASTERN_EDT = timezone(timedelta(hours=-4), name="EDT")
EASTERN_EST = timezone(timedelta(hours=-5), name="EST")

LIFETIME_KEY = "lifetime"
LIFETIME_LABEL = "Lifetime"

# Lookups for these IGNs fail like an unknown name. Match is case-insensitive.
BLOCKED_USERNAMES = frozenset({"chatsura"})
BLOCKED_LOOKUP_MESSAGE = "you mispelled their name dumbass"


def is_blocked_username(username: str | None) -> bool:
    return bool(username) and username.strip().lower() in BLOCKED_USERNAMES


@dataclass(frozen=True)
class StatPeriod:
    """A named stats window: lifetime-minus-baseline while open, frozen after end_at."""

    key: str
    label: str
    choice_name: str
    start_at: datetime
    end_at: datetime | None = None
    min_games: int = 75
    # None means /bbalb uses the global leaderboard floor.
    min_games_leaderboard: int | None = None


SEASON4 = StatPeriod(
    key="season4",
    label="Season 4",
    choice_name="season4",
    start_at=datetime(2026, 7, 28, 19, 0, tzinfo=BOT_TIMEZONE),
    # Inclusive of games through 5:59 AM Eastern; off-season starts at 6:00 AM.
    # Sep 8, 2026 is during DST → EDT.
    end_at=datetime(2026, 9, 8, 6, 0, tzinfo=EASTERN_EDT),
)
# Season 5 starts 2026-09-22 08:09 UTC (17:09 JST). S4 Off-Season is view-only
# from this instant; later games only count toward Season 5.
SEASON5_START_AT = datetime(2026, 9, 22, 8, 9, tzinfo=timezone.utc)
S4_OFFSEASON = StatPeriod(
    key="s4offseason",
    label="S4 Off-Season",
    choice_name="s4 off-season",
    start_at=SEASON4.end_at,
    end_at=SEASON5_START_AT,
    min_games=15,
)
# Season 5 ends / S5 Off-Season starts 2026-11-03 6:00 AM Eastern.
# Nov 3 is after DST ends (Nov 1) → EST.
S5_OFFSEASON_START_AT = datetime(2026, 11, 3, 6, 0, tzinfo=EASTERN_EST)
SEASON5 = StatPeriod(
    key="season5",
    label="Season 5",
    choice_name="season5",
    start_at=SEASON5_START_AT,
    end_at=S5_OFFSEASON_START_AT,
)
# Season 6 starts 2026-11-17 20:21 UTC (15:21 EST). S5 Off-Season is view-only
# from this instant; later games only count toward Season 6.
SEASON6_START_AT = datetime(2026, 11, 17, 20, 21, tzinfo=timezone.utc)
S5_OFFSEASON = StatPeriod(
    key="s5offseason",
    label="S5 Off-Season",
    choice_name="s5 off-season",
    start_at=S5_OFFSEASON_START_AT,
    end_at=SEASON6_START_AT,
    min_games=25,
)
# Season 6 ends / S6 Off-Season starts 2026-12-29 21:03 UTC.
S6_OFFSEASON_START_AT = datetime(2026, 12, 29, 21, 3, tzinfo=timezone.utc)
SEASON6 = StatPeriod(
    key="season6",
    label="Season 6",
    choice_name="season6",
    start_at=SEASON6_START_AT,
    end_at=S6_OFFSEASON_START_AT,
    min_games=50,
    min_games_leaderboard=50,
)
S6_OFFSEASON = StatPeriod(
    key="s6offseason",
    label="S6 Off-Season",
    choice_name="s6 off-season",
    start_at=S6_OFFSEASON_START_AT,
    min_games=25,
)

STAT_PERIODS: dict[str, StatPeriod] = {
    SEASON4.key: SEASON4,
    S4_OFFSEASON.key: S4_OFFSEASON,
    SEASON5.key: SEASON5,
    S5_OFFSEASON.key: S5_OFFSEASON,
    SEASON6.key: SEASON6,
    S6_OFFSEASON.key: S6_OFFSEASON,
}

# Backward-compatible aliases used throughout the bot.
SEASON4_KEY = SEASON4.key
SEASON4_LABEL = SEASON4.label
SEASON4_START_AT = SEASON4.start_at
SEASON4_END_AT = SEASON4.end_at
S4_OFFSEASON_KEY = S4_OFFSEASON.key
S4_OFFSEASON_LABEL = S4_OFFSEASON.label
S4_OFFSEASON_START_AT = S4_OFFSEASON.start_at
S4_OFFSEASON_END_AT = S4_OFFSEASON.end_at
SEASON5_KEY = SEASON5.key
SEASON5_LABEL = SEASON5.label
SEASON5_START_AT = SEASON5.start_at
SEASON5_END_AT = SEASON5.end_at
S5_OFFSEASON_KEY = S5_OFFSEASON.key
S5_OFFSEASON_LABEL = S5_OFFSEASON.label
S5_OFFSEASON_START_AT = S5_OFFSEASON.start_at
S5_OFFSEASON_END_AT = S5_OFFSEASON.end_at
SEASON6_KEY = SEASON6.key
SEASON6_LABEL = SEASON6.label
SEASON6_START_AT = SEASON6.start_at
SEASON6_END_AT = SEASON6.end_at
S6_OFFSEASON_KEY = S6_OFFSEASON.key
S6_OFFSEASON_LABEL = S6_OFFSEASON.label
S6_OFFSEASON_START_AT = S6_OFFSEASON.start_at
S6_OFFSEASON_END_AT = S6_OFFSEASON.end_at


def _utc(dt: datetime) -> datetime:
    return dt.astimezone(timezone.utc)


def get_period(key: str) -> StatPeriod | None:
    return STAT_PERIODS.get(key)


def period_label(key: str) -> str:
    if key == LIFETIME_KEY:
        return LIFETIME_LABEL
    period = STAT_PERIODS.get(key)
    return period.label if period else key


def next_period(period_key: str) -> StatPeriod | None:
    """The period that starts exactly when `period_key` ends, if any."""
    period = STAT_PERIODS.get(period_key)
    if period is None or period.end_at is None:
        return None
    end = _utc(period.end_at)
    for candidate in STAT_PERIODS.values():
        if candidate.key != period.key and _utc(candidate.start_at) == end:
            return candidate
    return None


def previous_period(period_key: str) -> StatPeriod | None:
    """The period that ended exactly when `period_key` starts, if any."""
    period = STAT_PERIODS.get(period_key)
    if period is None:
        return None
    start = _utc(period.start_at)
    for candidate in STAT_PERIODS.values():
        if candidate.key != period.key and candidate.end_at is not None and _utc(candidate.end_at) == start:
            return candidate
    return None


def default_period_key(now: datetime | None = None) -> str:
    """Latest open seasonal period, else the latest started one, else lifetime."""
    current = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    started = [p for p in STAT_PERIODS.values() if current >= _utc(p.start_at)]
    if not started:
        return LIFETIME_KEY
    open_periods = [p for p in started if p.end_at is None or current < _utc(p.end_at)]
    pool = open_periods or started
    return max(pool, key=lambda p: _utc(p.start_at)).key


def period_choice_values() -> list[tuple[str, str]]:
    """Discord slash-command (name, value) pairs, newest seasonal period first."""
    items = [
        (p.choice_name, p.key)
        for p in sorted(STAT_PERIODS.values(), key=lambda p: _utc(p.start_at), reverse=True)
    ]
    items.append((LIFETIME_KEY, LIFETIME_KEY))
    return items
