#!/usr/bin/env python3
"""Live system-clock timezone converter. Python 3.11+ on Linux, macOS and Windows.

Run: tzclock
     tzclock --zone Asia/Seoul --once

Arrows select a menu item; Enter applies it. / searches all IANA zones.
Esc leaves search, F returns to favorites, Q quits outside search.
Uses the machine's clock and installed timezone database; no network access.
"""

import argparse
from . import __version__
from datetime import datetime, timezone
import sys
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError, available_timezones

FAVORITES = [
    "Europe/Warsaw", "Asia/Seoul", "Asia/Taipei", "Asia/Hong_Kong",
    "Asia/Tokyo", "UTC", "Europe/London", "America/New_York",
    "America/Los_Angeles", "Australia/Sydney",
]


def clock_lines(zone, now=None):
    """Convert one aware instant, so all displayed clocks agree."""
    now = now if now is not None else datetime.now(timezone.utc)
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("The source time must be timezone-aware")
    local = now.astimezone()
    target = now.astimezone(zone)
    offset = target.strftime("%z")
    offset = offset[:3] + ":" + offset[3:]
    days = (target.date() - local.date()).days
    day_note = "same date as local" if days == 0 else f"{days:+d} day(s) from local"
    return [
        f"System local: {local:%Y-%m-%d  %H:%M:%S %Z}",
        f"Selected:     {zone.key}",
        f"              {target:%A, %Y-%m-%d}",
        f"              {target:%H:%M:%S}  {target.tzname()}  UTC{offset}",
        f"              {day_note}",
    ]


def terminal_app(screen, initial_zone):
    import curses

    try:
        curses.curs_set(0)
    except curses.error:
        pass
    screen.keypad(True)
    screen.timeout(200)
    active = ZoneInfo(initial_zone)
    favorites = list(dict.fromkeys([*FAVORITES, initial_zone]))
    favorites = [name for name in favorites if zone_exists(name)]
    all_zones = sorted(available_timezones() | set(favorites))
    searching = False
    query = ""
    index = favorites.index(initial_zone)
    status = ""

    def put(y, text, style=0):
        height, width = screen.getmaxyx()
        if 0 <= y < height and width > 1:
            try:
                screen.addnstr(y, 0, text, width - 1, style)
            except curses.error:
                pass  # Resizing can race the screen update.

    while True:
        items = ([z for z in all_zones if query.casefold().replace(" ", "_")
                  in z.casefold()] if searching else favorites)
        index = min(max(0, index), max(0, len(items) - 1))
        height, width = screen.getmaxyx()
        screen.erase()
        if height < 16 or width < 48:
            put(0, "Please resize to at least 48 columns x 16 rows.")
            put(1, "Esc or Q: quit")
            screen.refresh()
            key = screen.getch()
            if key in (27, ord("q"), ord("Q")):
                return
            continue
        put(0, "TIMEZONE CONVERTER | live system clock", curses.A_BOLD)
        for row, line in enumerate(clock_lines(active), 2):
            put(row, line, curses.A_BOLD if row == 5 else 0)
        put(8, f"Search all timezones: {query}_" if searching else "Quick choices")
        capacity = height - 13
        start = max(0, min(index - capacity // 2, len(items) - capacity))
        for row, name in enumerate(items[start:start + capacity], 9):
            selected = row - 9 + start == index
            marker = "*" if name == active.key else " "
            put(row, f"{marker} {name}", curses.A_REVERSE if selected else 0)
        if not items:
            put(9, "No matches. Backspace to edit; Esc for favorites.")
        put(height - 3, status or f"{len(items)} zones | * = displayed timezone")
        put(height - 2, "Up/Down: choose   Enter: apply   Esc: favorites" if searching
            else "Up/Down: choose   Enter: apply   /: search")
        put(height - 1, "Type to filter (Q is a search character)." if searching
            else "F: favorites   Q: quit   Refreshes automatically")
        screen.refresh()
        try:
            key = screen.get_wch()
        except curses.error:
            continue
        status = ""
        if key == curses.KEY_UP:
            index = max(0, index - 1)
        elif key == curses.KEY_DOWN:
            index = min(len(items) - 1, index + 1)
        elif key == curses.KEY_NPAGE:
            index = min(len(items) - 1, index + capacity)
        elif key == curses.KEY_PPAGE:
            index = max(0, index - capacity)
        elif key in ("\n", "\r", curses.KEY_ENTER):
            if items:
                active = ZoneInfo(items[index])
                status = f"Now displaying {active.key}"
        elif key == "\x1b":
            searching, query, index = False, "", 0
        elif searching:
            if key in (curses.KEY_BACKSPACE, "\x7f", "\b"):
                query, index = query[:-1], 0
            elif isinstance(key, str) and key.isprintable():
                query, index = query + key, 0
        elif key in ("q", "Q"):
            return
        elif key == "/":
            searching, query, index = True, "", 0
        elif key in ("f", "F"):
            index = 0


def zone_exists(name):
    try:
        ZoneInfo(name)
        return True
    except ZoneInfoNotFoundError:
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--version", action="version", version=f"tzclock {__version__}")
    parser.add_argument("--zone", default="Europe/Warsaw", help="Initial IANA timezone")
    parser.add_argument("--once", action="store_true", help="Print once without a menu")
    args = parser.parse_args()
    try:
        zone = ZoneInfo(args.zone)
    except (ZoneInfoNotFoundError, ValueError):
        parser.error(f"Timezone unavailable: {args.zone!r}. Use an IANA name such as "
                     "Asia/Seoul. If timezone data is missing, install the tzdata package.")
    if args.once or not (sys.stdin.isatty() and sys.stdout.isatty()):
        print("\n".join(clock_lines(zone)))
        return
    try:
        import curses
    except ImportError:
        parser.exit(1, "Interactive mode requires curses (included in most macOS/Linux "
                    "Python builds; provided by windows-curses on Windows). Reinstall with pip "
                    "to restore dependencies, or use --once for plain output.\n")
    try:
        curses.wrapper(terminal_app, args.zone)
    except KeyboardInterrupt:
        pass
    except curses.error as exc:
        parser.exit(1, f"Terminal could not initialize: {exc}. Try --once.\n")


if __name__ == "__main__":
    main()
