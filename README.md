# CyDJ

[![Cynthia](https://img.shields.io/github/v/release/serenagrace/cynthia?label=Cynthia)](https://github.com/serenagrace/cynthia)
[![Tests](https://github.com/serenagrace/cydj/actions/workflows/tests.yml/badge.svg)](https://github.com/serenagrace/cydj/actions/workflows/tests.yml)

CyDJ is an optional Discord voice music plugin for Cynthia. It requires Cynthia
with API 1 plugin support, Python 3.11, FFmpeg and Opus. It runs playback in
Cynthia's bot process because Discord voice connections cannot be shared with a
daemon.

## Installation

Install FFmpeg and the Opus runtime:

```bash
# Debian / Ubuntu
sudo apt install ffmpeg libopus0

# Arch Linux
sudo pacman -S ffmpeg opus
```

Install Cynthia with Python 3.11 and add CyDJ to `plugins.toml`:

```toml
plugins = ["serenagrace/cydj"]
```

Shorthand requires Cynthia 2.0.3 or later. Merge entries into your existing
`plugins` array. Older hosts require explicitly named `[[plugins]]`
entries with full GitHub URLs.

Restart Cynthia in its non-root virtual environment to install and load CyDJ.
See Cynthia's plugin guide for trust, installation and updates. Removing the
entry disables music commands and the cog on restart.

Add `music` to `allowed_commands` in the relevant global or guild permissions.
The bot also needs Connect and Speak permissions in the user's voice channel.

## Commands

`/music play` and `/music search` queue YouTube tracks, playlists or albums;
`/music play` without a query resumes playback. `/music pause`, `/music skip`,
`/music stop`, `/music queue`, `/music clear`, `/music join` and `/music leave`
control playback and the voice connection. `/music pin`, `/music pins` and
`/music unpin` manage preferred search results.

Queues are per guild, hold up to 100 tracks, and reset on restart. Playlists
are limited to 50 playable tracks. Live streams are not queued. The bot leaves
when no human listeners remain or playback has been idle for 30 minutes.
Pins persist in the existing `music_pins.json` on Cynthia's drive; they remain
available after migration. Without a drive, pins reset on restart.

Public YouTube videos do not require login. To access restricted content,
optionally set `YTDL_COOKIES_FILE` in Cynthia's working-directory `.env` to a
Netscape-format cookies file exported from a browser. Keep cookies in the
working directory, never on the drive or in Git.

## Development

Install Cynthia and test dependencies in a Python 3.11 virtual environment,
then install CyDJ with `python -m pip install -e ".[dev]"`. Run tests with
`python -m pytest`. Tests use simulated voice connections and do not require
Discord or YouTube access.

Run `env/bin/pre-commit install --install-hooks` to enable formatting checks on
commits and pushes. Activate `env` before running `bin/black.sh` to format the
project.

CyDJ is licensed under GPL-3.0-or-later.
