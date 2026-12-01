#!/bin/bash
# One-time reminder (JP, 2026-11-30): shows a macOS notification and removes its own launchd job. Usage: reminder_once.sh LABEL "message"
osascript -e "display notification \"$2\" with title \"LIVES reminder\" sound name \"Glass\""
launchctl bootout "gui/$(id -u)/$1" 2>/dev/null; rm -f "$HOME/Library/LaunchAgents/$1.plist"
