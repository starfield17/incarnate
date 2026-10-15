#!/usr/bin/env bash
# ratchet.sh NAME BASELINE_FILE COMMAND...
# COMMAND must print a single integer on stdout.
set -uo pipefail

if [ "$#" -lt 3 ]; then
  echo "usage: ratchet.sh NAME BASELINE_FILE COMMAND..." >&2
  exit 2
fi
name="$1"; baseline_file="$2"; shift 2

if current=$("$@"); then
  if ! [[ "$current" =~ ^(0|[1-9][0-9]*)$ ]]; then
    echo "ratchet:$name: command must print a single non-negative integer" >&2
    exit 2
  fi
else
  echo "ratchet:$name: counting command failed" >&2
  exit 2
fi
if [ ! -e "$baseline_file" ]; then
  printf '%s\n' "$current" > "$baseline_file" || exit 2
  echo "ratchet:$name: baseline set to $current"
  exit 0
fi
if ! baseline=$(cat "$baseline_file") || ! [[ "$baseline" =~ ^(0|[1-9][0-9]*)$ ]]; then
  echo "ratchet:$name: baseline must contain a single non-negative integer" >&2
  exit 2
fi

if [ "$current" -gt "$baseline" ]; then
  echo "ratchet:$name: $baseline -> $current. This change added $((current - baseline))." >&2
  echo "Fix it here, or make the exception explicit and raise the baseline in its own commit." >&2
  exit 1
elif [ "$current" -lt "$baseline" ]; then
  echo "ratchet:$name: down to $current from $baseline. Update $baseline_file in this commit." >&2
  exit 1
fi
echo "ratchet:$name: $current (unchanged)"
