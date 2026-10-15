#!/usr/bin/env bash
# ratchet.sh NAME BASELINE_FILE COMMAND...
# COMMAND must print a single integer on stdout.
set -uo pipefail

name="$1"; baseline_file="$2"; shift 2

current=$("$@" 2>/dev/null | tail -1 | tr -dc '0-9')
[ -z "$current" ] && { echo "ratchet:$name: command produced no count" >&2; exit 2; }
[ -f "$baseline_file" ] || { echo "$current" > "$baseline_file"; echo "ratchet:$name: baseline set to $current"; exit 0; }
baseline=$(tr -dc '0-9' < "$baseline_file")

if [ "$current" -gt "$baseline" ]; then
  echo "ratchet:$name: $baseline -> $current. This change added $((current - baseline))." >&2
  echo "Fix it here, or make the exception explicit and raise the baseline in its own commit." >&2
  exit 1
elif [ "$current" -lt "$baseline" ]; then
  echo "ratchet:$name: down to $current from $baseline. Update $baseline_file in this commit." >&2
  exit 1
fi
echo "ratchet:$name: $current (unchanged)"
