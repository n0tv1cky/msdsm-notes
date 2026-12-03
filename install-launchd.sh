#!/bin/bash
# Installs (or with --uninstall removes) the weekly notes LaunchAgent.
#
# The run is due from Sunday 07:00. launchd also fires at 07:00, 13:30, 17:30
# and 22:00 every day, but weekly_notes.py exits at once unless a run is due
# and it is outside class and sync hours. So if the Mac was asleep or a class
# was on, the next slot catches up. Slots missed while asleep fire on wake.
set -euo pipefail
REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
DEPLOY_DIR="$HOME/.msdsm-notes"
LABEL="com.n0tv1cky.msdsm-weekly-notes"
PLIST="$HOME/Library/LaunchAgents/${LABEL}.plist"
launchctl bootout "gui/$(id -u)/${LABEL}" 2>/dev/null || true
if [ "${1:-}" = "--uninstall" ]; then rm -f "$PLIST"; echo "Removed."; exit 0; fi

mkdir -p "$DEPLOY_DIR"; chmod 700 "$DEPLOY_DIR"
sed "s#__REPO__#${REPO_DIR}#" "$REPO_DIR/weekly-notes.sh" > "$DEPLOY_DIR/weekly-notes.sh"
chmod +x "$DEPLOY_DIR/weekly-notes.sh"
SLOTS=""
for t in "7 0" "13 30" "17 30" "22 0"; do
  set -- $t
  SLOTS+="    <dict><key>Hour</key><integer>$1</integer><key>Minute</key><integer>$2</integer></dict>"$'\n'
done
cat > "$PLIST" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key><string>${LABEL}</string>
    <key>ProgramArguments</key>
    <array><string>/bin/bash</string><string>${DEPLOY_DIR}/weekly-notes.sh</string></array>
    <key>EnvironmentVariables</key>
    <dict>
        <key>PATH</key><string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string>
        <key>HOME</key><string>${HOME}</string>
    </dict>
    <key>StartCalendarInterval</key>
    <array>
${SLOTS}    </array>
    <key>StandardOutPath</key><string>${DEPLOY_DIR}/weekly.log</string>
    <key>StandardErrorPath</key><string>${DEPLOY_DIR}/weekly.log</string>
    <key>RunAtLoad</key><false/>
</dict>
</plist>
PLIST
plutil -lint "$PLIST"
launchctl bootstrap "gui/$(id -u)" "$PLIST"
echo "Installed. Log: ${DEPLOY_DIR}/weekly.log  Summary: ${DEPLOY_DIR}/last-summary.txt"
