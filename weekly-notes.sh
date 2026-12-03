#!/bin/bash
# Launched by launchd from a copy in ~/.msdsm-notes (macOS blocks background
# jobs from executing a script inside ~/Documents). install-launchd.sh fills in
# the repo path. caffeinate keeps the Mac from idle-sleeping mid-run.
exec /usr/bin/caffeinate -i python3 "__REPO__/scripts/weekly_notes.py" --scheduled
