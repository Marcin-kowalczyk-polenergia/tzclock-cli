# tzclock-cli

See your local time and the time in another city side by side in the terminal.
The `tzclock` command shows the selected city's date, UTC offset and whether
it is already tomorrow there. It reads your system clock and timezone data
and works offline.

## Installation

```sh
python -m pip install tzclock-cli
tzclock --zone Asia/Seoul --once
```

The package is named `tzclock-cli`. The installed command is `tzclock`.
If the launcher is outside your `PATH`, run `python -m tzclock` with the same
arguments. With pipx, use `pipx install tzclock-cli`. Inside a conda
environment, activate it and use the pip command above.

This version requires Python 3.11 or newer. Version 0.1.0 also supports
Python 3.9 and 3.10. On Windows, choose a Python version and architecture for
which a compatible `windows-curses` wheel is available.

## Check the time once

```sh
tzclock --zone Asia/Seoul --once
```

For example, on a machine set to Warsaw at 17:30 on Thursday, January 15, 2026,
Seoul is already on Friday.

```text
System local: 2026-01-15  17:30:00 CET
Selected:     Asia/Seoul
              Friday, 2026-01-16
              01:30:00  KST  UTC+09:00
              +1 day(s) from local
```

Use an IANA timezone name such as `Europe/Warsaw`, `Asia/Taipei` or
`America/New_York`. When either standard input or output is redirected,
`tzclock` automatically prints one reading and exits.

## Use the live clock

Run `tzclock` in a terminal to start with Warsaw selected, or
`tzclock --zone Asia/Seoul` to open a different zone. The local clock
always follows the machine. The menu needs at least 48 columns and 16 rows.

| Key | Action |
| --- | --- |
| ↑ / ↓ or Page Up / Page Down | Move through the list |
| Enter | Show the highlighted zone |
| / | Search all installed timezones by name |
| Backspace | Edit the search |
| Esc | Return to favorites |
| Q | Quit from favorites |

While searching, `q` is a search character. Press Esc then Q to quit, or use
Ctrl+C. Favorites include Warsaw, Seoul, Taipei, Hong Kong, Tokyo and UTC.

## Platform notes

- **Linux and macOS.** The menu uses the Python installation's `curses`
  module. On a minimal build without it, `--once` still works.
- **Windows.** Pip installs `windows-curses` as a Windows dependency, even
  if you plan to use only `--once`. CI checks for a compatible Windows x64
  CPython 3.15 wheel on pull requests, pushes to `main`, release tests and a
  weekly schedule. When PyPI has the wheel, the job imports `curses` and
  runs the clock tests.
- **Daylight saving time.** Python's `zoneinfo` uses the system timezone
  database when available and falls back to the installed `tzdata` package.
- **Upgrading a standalone copy.** An old `/usr/local/bin/tzclock` can still
  win the launcher lookup. Use `command -v tzclock` on macOS/Linux or
  `where.exe tzclock` on Windows, then check the installed package with
  `python -m tzclock --version`.

## Development

```sh
python -m pip install -e .
python -m unittest discover -s tests -v
```

[PyPI](https://pypi.org/project/tzclock-cli/) ·
[Source](https://github.com/Marcin-kowalczyk-polenergia/tzclock-cli) ·
[Issues](https://github.com/Marcin-kowalczyk-polenergia/tzclock-cli/issues) ·
[Changelog](https://github.com/Marcin-kowalczyk-polenergia/tzclock-cli/blob/main/CHANGELOG.md) ·
[Release procedure](https://github.com/Marcin-kowalczyk-polenergia/tzclock-cli/blob/main/PUBLISH.md) ·
[MIT license](https://github.com/Marcin-kowalczyk-polenergia/tzclock-cli/blob/main/LICENSE)
